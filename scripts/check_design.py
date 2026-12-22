#!/usr/bin/env python3
"""Check the shed design against its planning limits and its own documents.

Usage: scripts/check_design.py [repository-root]

Reads design/parameters.toml, derives the dimensions that follow from it and
reports every problem found:

- a planning height limit is exceeded, or the door does not fit its opening;
- a document no longer quotes a derived figure (see `document_claims`);
- a costing row, subtotal or VAT line does not add up;
- a relative Markdown link points at a missing file.

Exits 0 when there are none and 1 otherwise. Standard library only; needs
Python 3.11 or later for tomllib.

This checks consistency, not structural adequacy or legal compliance.
"""

import math
import re
import sys
import tomllib
from pathlib import Path

COSTINGS = "04-materials-and-costings.md"


def derive(p):
    """Return the dimensions implied by the parameters, in mm and degrees.

    Horizontal positions are measured from the outer face of the rear wall
    frame, positive toward the front. The rafter underside passes through the
    inner edge of the rear plate and the outer edge of the front plate.
    """
    frame, timber, walls, roof = p["frame"], p["timber"], p["walls"], p["roof"]
    plate = timber["thickness"]
    run = frame["width"] - timber["wall_depth"]
    rise = walls["front_height"] - walls["rear_height"]
    slope = rise / run
    cos = math.cos(math.atan(slope))

    deck = p["site"]["ground_clearance"] + timber["floor_depth"] + p["sheet"]["floor_deck"]
    build_up = (timber["rafter_depth"] + p["sheet"]["roof_deck"]) / cos + p["sheet"]["epdm"]

    def underside(x):
        return walls["rear_height"] + (x - timber["wall_depth"]) * slope

    def roof_top(x):
        return deck + underside(x) + build_up

    zone_edge = p["limits"]["boundary_zone"] - p["site"]["rear_boundary"]
    front_tip = frame["width"] + roof["front_overhang"]
    osb = p["sheet"]["wall_osb"]
    batten = osb + p["cladding"]["batten"]
    board = batten + p["cladding"]["board"]
    skirt = timber["floor_depth"] + p["sheet"]["floor_deck"]

    def eaves_gap(x, wall):
        block_top = walls[wall] + timber["wall_depth"]
        return underside(x) + timber["rafter_depth"] / cos - block_top

    header = 2 * plate
    return {
        "run": run,
        "rise": rise,
        "pitch": math.degrees(math.atan(slope)),
        "deck": deck,
        "build_up": build_up,
        "rafter": (roof["rear_overhang"] + front_tip) / cos,
        "roof_length": frame["length"] + 2 * roof["gable_overhang"],
        "rear_tip": roof_top(-roof["rear_overhang"]),
        "zone_height": roof_top(min(max(zone_edge, -roof["rear_overhang"]), front_tip)),
        "eaves": roof_top(frame["width"]),
        "overall": roof_top(front_tip),
        "joist": frame["width"] - 2 * plate,
        "front_stud": walls["front_height"] - 2 * plate,
        "rear_stud": walls["rear_height"] - 2 * plate,
        "gable_plate": (frame["width"] - 2 * timber["wall_depth"]) / cos,
        "gable_studs": [
            underside(x) - plate - plate / cos for x in walls["gable_stud_centres"]
        ],
        "rear_osb": walls["rear_osb_top"] + skirt,
        "rear_cladding": walls["rear_cladding_top"] + skirt,
        "rear_cladding_area": (frame["length"] + 2 * board) * (walls["rear_cladding_top"] + skirt) / 1e6,
        "trimmed_length": frame["length"] + 2 * (board + p["cladding"]["trim"]),
        "trimmed_width": frame["width"] + 2 * (board + p["cladding"]["trim"]),
        "eaves_block": frame["spacing"] - plate,
        "end_block": frame["spacing"] - 1.5 * plate,
        "trim_to_boundary": p["site"]["rear_boundary"] - board - p["cladding"]["trim"],
        "head_overhang": walls["rear_height"] - run,
        "rear_osb_room": underside(-osb) - walls["rear_osb_top"],
        "rear_batten_room": underside(-batten) - walls["rear_batten_top"],
        "rear_cladding_room": underside(-board) - walls["rear_cladding_top"],
        "front_osb": walls["front_layers_top"] + skirt,
        "front_room": walls["front_height"] - walls["front_layers_top"],
        "gable_board": frame["width"] + 2 * batten,
        "rear_gap": eaves_gap(0, "rear_height"),
        "rear_gap_inner": eaves_gap(plate, "rear_height"),
        "front_gap": eaves_gap(frame["width"] - plate, "front_height"),
        "front_gap_outer": eaves_gap(frame["width"], "front_height"),
        "king_gap": p["door"]["opening_width"] + 2 * plate,
        "opening_height": plate + p["door"]["trimmer_length"],
        "cripple": walls["front_height"] - 2 * plate - header - p["door"]["trimmer_length"],
    }


def check_limits(p, d):
    """Return a problem for each planning or fit limit the design breaks."""
    limits, door = p["limits"], p["door"]
    problems = [
        f"{name} is {d[key]:.0f}mm; the limit is {limits[limit]}mm"
        for name, key, limit in (
            ("height at the edge of the boundary zone", "zone_height", "boundary_height"),
            ("eaves height", "eaves", "eaves_height"),
            ("overall height", "overall", "overall_height"),
        )
        if d[key] > limits[limit]
    ]
    if door["opening_width"] <= door["leaf_width"] or d["opening_height"] <= door["leaf_height"]:
        problems.append("the door leaf does not fit its opening")
    if d["cripple"] < 0:
        problems.append("the door header does not fit under the front top plate")
    problems += [
        f"the rear wall {layer} hits the rafters"
        for layer in ("osb", "batten", "cladding")
        if d[f"rear_{layer}_room"] <= p["roof"]["birdsmouth_tolerance"]
    ]
    if d["front_room"] <= p["roof"]["birdsmouth_tolerance"]:
        problems.append("the front wall layers hit the rafters")
    if min(d["rear_gap"], d["front_gap"]) <= p["roof"]["birdsmouth_tolerance"]:
        problems.append("the eaves blocks leave no ventilation gap under the roof deck")
    return problems


def document_claims(p, d):
    """Return {document: [text it must contain]} built from the derived figures.

    When a dimension gets quoted somewhere new, add it here so that it cannot
    go stale. Whitespace is collapsed before matching, so text may wrap.
    """
    frame, walls, limits = p["frame"], p["walls"], p["limits"]
    n = {key: round(value) for key, value in d.items() if key not in ("pitch", "gable_studs")}
    pitch = f"{d['pitch']:.1f}°"
    margin = limits["boundary_height"] - n["zone_height"]
    studs = [round(length) for length in d["gable_studs"]]
    return {
        "00-overview.md": [
            f"{frame['length']}mm x {frame['width']}mm",
            f"~{n['trimmed_length']}mm x {n['trimmed_width']}mm",
            f"~{n['trim_to_boundary']}mm from corner trim",
            f"**Front wall**: {walls['front_height']}mm (studs {n['front_stud']}mm)",
            f"**Rear wall**: {walls['rear_height']}mm (studs {n['rear_stud']}mm)",
            f"**Roof fall**: {n['rise']}mm over the {n['run']}mm between rafter bearings = ~{pitch}",
            f"| Rear overhang tip | ~{n['rear_tip']}mm |",
            f"| Point 1m from rear boundary | **~{n['zone_height']}mm** | "
            f"**{limits['boundary_height']}mm** | **~{margin}mm** |",
            f"| Front overhang tip (highest point) | **~{n['overall']}mm** |",
        ],
        "01-planning-regulations.md": [
            f"| Any part **within 1m of a boundary** | **{limits['boundary_height']}mm** | ~{n['zone_height']}mm |",
            f"| Eaves height | {limits['eaves_height']}mm | ~{n['eaves']}mm",
            f"| Overall height | {limits['overall_height']}mm | ~{n['overall']}mm",
            f"= **{n['deck']}mm** to floor deck",
            f"~{n['build_up']}mm vertically above the rafter underside",
            f"**~{n['rear_tip']}mm** |",
            f"**~{n['zone_height']}mm** |",
            f"**~{n['eaves']}mm** |",
            f"**~{n['overall']}mm** |",
            f"**Margin at the critical point is ~{margin}mm.**",
            f"**{p['site']['rear_boundary']}mm from the rear boundary**",
            f"~{n['trim_to_boundary']}mm at the corner trim",
        ],
        "02-foundations.md": [
            f"~{margin}mm of margin",
            f"**{p['site']['ground_clearance']}mm**",
        ],
        "03-structural-design.md": [
            f"| {walls['front_height']}mm | {n['front_stud']}mm |",
            f"| {walls['rear_height']}mm | {n['rear_stud']}mm |",
            f"| Pitch angle | ~{pitch} |",
            f"**~{n['rafter']}mm**",
            f"| Roof length (outside fly rafters) | {n['roof_length']}mm |",
            f"= {n['joist']}mm (short ends",
            f"~{n['gable_plate']}mm along the slope",
            "| Length at stud centreline | " + " | ".join(f"{s}mm" for s in studs) + " |",
            f"**{n['king_gap']}mm apart**",
            f"x ~{n['opening_height']}mm high above the floor deck",
            f"= {walls['front_height']}mm wall height",
            f"**Cripples**: {n['cripple']}mm",
            f"| Rear | 1200 + 1200 + 800 | {n['rear_osb']}mm |",
            f"| {n['rear_cladding']}mm | {d['rear_cladding_area']:.2f}m² |",
            f"| Top of rear sheathing | {walls['rear_osb_top']}mm |",
            f"| Top of front sheathing, battens and cladding | {walls['front_layers_top']}mm |",
            f"plus 780mm strip above door | {n['front_osb']}mm |",
            f"stop {walls['rear_height'] - walls['rear_osb_top']}mm below",
            f"only ~{n['rear_osb_room']}mm",
            f"12 are ~{n['eaves_block']}mm long and the 4 in the end bays ~{n['end_block']}mm",
            f"| Top of rear battens | {walls['rear_batten_top']}mm |",
            f"| Top of rear cladding | {walls['rear_cladding_top']}mm |",
            f"| Gap above rear blocks | ~{n['rear_gap']}-{n['rear_gap_inner']}mm |",
            f"| Gap above front blocks | ~{n['front_gap']}-{n['front_gap_outer']}mm |",
            f"{n['gable_board']}mm long",
            f"~{n['trim_to_boundary']}mm to the boundary",
        ],
        COSTINGS: [
            f"~{n['eaves_block']}mm (12) and ~{n['end_block']}mm (4)",
            f"| {n['front_stud']}mm | 8 |",
            f"| {n['rear_stud']}mm | 9 |",
            f"| {min(studs)}-{max(studs)}mm | 10 |",
            f"| Door trimmers | {p['door']['trimmer_length']}mm |",
            f"{n['king_gap']}mm",
        ],
        "05-build-guide.md": [
            f"**Front wall ({frame['length']}mm x {walls['front_height']}mm)",
            f"**Rear wall ({frame['length']}mm x {walls['rear_height']}mm)",
            f"{n['front_stud']}mm (= {walls['front_height']} -",
            f"studs cut to {n['rear_stud']}mm",
            "Centreline lengths: " + ", ".join(map(str, studs)) + "mm",
            f"~{n['rafter']}mm long",
            f"{n['cripple']}mm cripples",
            f"| Rear | 1200 + 1200 + 800 | {n['rear_osb']}mm |",
            f"Finish {walls['front_layers_top']}mm above the deck at the front",
            f"plus 780mm strip above door | {n['front_osb']}mm |",
            f"top **{walls['rear_height'] - walls['rear_osb_top']}mm below",
            f"Rear OSB stops {walls['rear_height'] - walls['rear_osb_top']}mm below",
            f"~{n['eaves_block']}mm long, or ~{n['end_block']}mm",
            f"deck by ~{n['head_overhang']}mm",
            f"~{n['rear_gap']}-{n['rear_gap_inner']}mm at the rear, "
            f"~{n['front_gap']}-{n['front_gap_outer']}mm at the front",
            f"{walls['rear_batten_top']}mm above the deck",
            f"{walls['rear_cladding_top']}mm above the deck",
            f"{n['gable_board']}mm long",
            f"**{n['king_gap']}mm apart**",
            f"(design ~{n['zone_height']}mm)",
            f"It should be **~{round(d['zone_height'] - p['sheet']['roof_deck'] - p['sheet']['epdm'])}mm**",
        ],
    }


def check_documents(root, claims):
    """Return a problem for each claim missing from its document."""
    problems = []
    for name, expected in claims.items():
        text = " ".join((root / name).read_text(encoding="utf-8").split())
        problems += [
            f"{name}: expected to find {claim!r}"
            for claim in expected
            if " ".join(claim.split()) not in text
        ]
    return problems


def money(cell):
    """Return a cell's amount in pence, or None unless it is one exact price."""
    match = re.fullmatch(r"~?£([\d,]+\.\d\d)", cell.replace("*", "").strip())
    return round(float(match[1].replace(",", "")) * 100) if match else None


def tables(text):
    """Yield each Markdown table as a list of (line number, cells) body rows."""
    rows = []
    for number, line in enumerate(text.splitlines() + [""], start=1):
        if line.startswith("|"):
            rows.append((number, [cell.strip() for cell in line.strip().strip("|").split("|")]))
        elif rows:
            yield rows[2:]
            rows = []


def check_costings(text, name=COSTINGS):
    """Return a problem for each price that disagrees with the rows above it.

    Checks quantity x unit price on item rows, then the running chain of
    (sub)total, VAT at 20%, total including VAT and 10% contingency. Totals of
    tables that contain a price range or whole-pound prices are skipped.
    """
    problems = []

    def expect(number, label, actual, expected):
        if abs(actual - expected) > 1:
            problems.append(
                f"{name}:{number}: {label} is £{actual / 100:.2f}, expected £{expected / 100:.2f}"
            )

    for rows in tables(text):
        items = 0
        exact = True
        subtotal = vat = total = None
        for number, cells in rows:
            label, amount = cells[0].replace("*", "").strip(), money(cells[-1])
            lowered = label.lower()
            if "contingency" in lowered:
                if amount is not None and total is not None:
                    expect(number, label, amount, round(total * 1.1))
            elif "vat (20%)" in lowered:
                if amount is not None and subtotal is not None:
                    vat = round(subtotal * 0.2)
                    expect(number, label, amount, subtotal + vat if lowered.startswith("+") else vat)
            elif "total" in lowered:
                if amount is None or not exact:
                    continue
                if vat is None:
                    expect(number, label, amount, items)
                    subtotal = amount
                else:
                    expect(number, label, amount, subtotal + vat)
                    total = amount
            elif amount is None:
                exact = False
            else:
                items += amount
                unit = money(cells[-2]) if len(cells) >= 4 else None
                if unit is not None and cells[-3].isdigit():
                    expect(number, label, amount, int(cells[-3]) * unit)
    return problems


def check_links(root):
    """Return a problem for each relative link to a file that does not exist.

    Skips docs/superpowers: its specs and plans are historical records.
    """
    problems = []
    for path in sorted([*root.glob("*.md"), *root.glob("docs/*.md"), *root.glob("design/**/*.md")]):
        for target in re.findall(r"\]\(([^)#\s]+)[^)]*\)", path.read_text(encoding="utf-8")):
            if not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
                problems.append(f"{path.relative_to(root)}: broken link to {target}")
    return problems


def main(argv):
    """Run every check, print the outcome and return the exit status."""
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    parameters = tomllib.loads((root / "design/parameters.toml").read_text(encoding="utf-8"))
    derived = derive(parameters)
    problems = (
        check_limits(parameters, derived)
        + check_documents(root, document_claims(parameters, derived))
        + check_costings((root / COSTINGS).read_text(encoding="utf-8"))
        + check_links(root)
    )
    for problem in problems:
        print(f"check-design: {problem}", file=sys.stderr)
    if problems:
        return 1
    print(
        f"check-design: ok (pitch {derived['pitch']:.1f}°, "
        f"{derived['zone_height']:.0f}mm at the edge of the boundary zone, "
        f"limit {parameters['limits']['boundary_height']}mm)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
