# Structural Design

## Timber Sizes Reference

| Common Name | Nominal | Actual Finished | Use |
|-------------|---------|-----------------|-----|
| 4x2 | 100x50mm | **47x100mm** | Floor joists, rafters, perimeter frame |
| 3x2 | 75x50mm | **47x75mm** | Wall studs, sole/top plates, door frame |
| - | 19x38mm | **19x38mm** | Counter battens |
| 2x2 | 50x50mm | **47x50mm** | Corner trim |

All structural timber: **C16/C24 grade, pressure-treated (tanalised)**.

---

## 1. Floor Frame

### Perimeter Frame (47x100mm C24 Treated)

```
    ◄────────────── 3200mm ──────────────►

    ╔══════════════════════════════════════╗  ▲
    ║                                      ║  │
    ║  Perimeter: 47x100mm C24 treated     ║  │
    ║                                      ║  1600mm
    ║  Joists run across 1600mm width      ║  │
    ║  (shorter span = less deflection)    ║  │
    ║                                      ║  │
    ╚══════════════════════════════════════╝  ▼
```

- **Long sides**: 2x 3200mm lengths (cut from 3.6m stock, 400mm offcuts for noggins)
- **Short ends**: 2x 1506mm lengths (cut from 1.8m or 2.4m stock)
  - Width = 1600mm - (2 x 47mm) = 1506mm (joists sit between long sides)
- **Corner joints**: Butt joint with 2x M10x100mm coach screws per corner
  OR 4x 100mm structural screws per corner

### Internal Joists (47x100mm C24 Treated)

- **Direction**: Across the 1600mm width (shorter span)
- **Spacing**: 400mm centres (o.c.)
- **Count**: 3200mm ÷ 400mm = 8 spaces → **7 intermediate joists** (plus 2 perimeter = 9 total)
- **Length**: 1506mm each (cut from 1.8m stock → 294mm offcut each)
- **Span**: 1506mm - well within safe span for 47x100mm C24 (~2400mm max for light loads)

```
    ◄──────────────── 3200mm ────────────────►

    ╔═══╤═══╤═══╤═══╤═══╤═══╤═══╤═══╤═══════╗  ▲
    ║   │   │   │   │   │   │   │   │         ║  │
    ║   │   │   │   │   │   │   │   │         ║  1600mm
    ║   │   │   │   │   │   │   │   │         ║  │
    ╚═══╧═══╧═══╧═══╧═══╧═══╧═══╧═══╧═══════╝  ▼
    400mm centres (9 joists total inc. perimeter)
```

### Noggins (Blocking)

- **Row**: Single central row at mid-span (~800mm from each end)
- **Material**: 47x100mm offcuts (~350mm each)
- **Installation**: Stagger left/right of centre line for easier nailing
- **Fixing**: 2x 90mm ring-shank nails or 75mm screws each end, skew-nailed

### Joist-to-Frame Connection

**Recommended: Joist hangers** (47mm minor/mini joist hangers)
- Easier for DIY, guaranteed strength
- 14 hangers needed (7 joists x 2 ends)
- Alternative: Skew-nail 2x 90mm nails each side

### Floor Deck

- **Material**: 18mm OSB3 structural board (2440x1220mm sheets)
- **Sheets needed**: 3 sheets (2 full + 1 cut to fill)
- **Layout**: Sheets perpendicular to joists, stagger joints
- **Fixing**: 50mm ring-shank nails or 40mm screws, 150mm spacing on edges, 300mm in field
- **Expansion gap**: 2-3mm between sheets and at perimeter walls
- **Optional**: Apply PVA glue to joist tops before fixing deck for added rigidity

---

## 2. Wall Frame Design

### Wall Heights

| Wall | Height (floor deck to top of top plate) | Stud Length (minus plates) | Internal Headroom |
|------|----------------------------------------|---------------------------|-------------------|
| **High wall** (away from boundary) | 2146mm | 2052mm | 2052mm (6'9") |
| **Low wall** (boundary side) | 2046mm | 1952mm | 1952mm (6'5") |
| **Gable ends** (1600mm walls) | 2046-2146mm (tapered) | Variable | Variable |

Stud length = Wall height - (2 x 47mm plates) = height - 94mm

> These wall heights are constrained by the 2500mm Scottish PD height limit.
> See [01-planning-regulations.md](01-planning-regulations.md) for the full
> ground-to-highest-point calculation.

### Wall Framing (47x75mm C24 Treated)

**Stud spacing: 400mm centres** on all walls.

#### High Wall (3200mm long, 2146mm high)

```
    ◄──────────────── 3200mm ────────────────►

    ┌─TOP PLATE (47x75mm)────────────────────┐  ▲
    │  │  │  │  │  │  │  │  │                │  │
    │  │  │  │  │  │  │  │  │   9 studs      │  2146mm
    │  │  │  │  │  │  │  │  │   @ 400mm c/c  │  │
    │  │  │  │  │  │  │  │  │                │  │
    └─SOLE PLATE (47x75mm)───────────────────┘  ▼
```

- **Studs**: 9 studs at 400mm centres (including corners)
- **Stud length**: 2052mm (cut from 2.4m stock → 348mm offcut)
- **Plates**: 2x 3200mm (cut from 3.6m stock)

#### Low Wall (3200mm long, 2046mm high)

- Same layout as high wall
- **Stud length**: 1952mm (cut from 2.4m stock → 448mm offcut)
- **Studs**: 9 at 400mm centres

#### Gable End Walls (1600mm wide, tapered 2046-2146mm)

```
                  2146mm
                 ╱│
               ╱  │
    Roof     ╱    │
    slope  ╱      │
         ╱  top   │
       ╱  plate   │
     ╱   (angled) │
    │─────────────│  2046mm
    │  │  │  │  │ │
    │  │  │  │  │ │  5 studs (inc. shared corners)
    │  │  │  │  │ │  = 3 intermediate studs per gable
    │  │  │  │  │ │
    └─────────────┘
    ◄── 1600mm ──►
```

- **Studs**: 5 per gable (including corner studs shared with long walls)
- **3 intermediate studs** per gable, cut to graduated heights
- **Top plate**: Cut at roof pitch angle (~3.6°)
- **Stud heights** (from boundary side): 1952mm, 1977mm, 2002mm, 2027mm, 2052mm
  (increasing by 25mm per 400mm = 100mm rise over 1600mm)

### Door Opening (762-768mm door)

Position the door in the **high wall** (2146mm / front wall, away from boundary).

```
    ◄──── variable ────►◄── 780mm ──►
    ┌──────────────────┬──HEADER──┬──────────┐
    │  │  │  │  │  K   │ T     T │  K  │  │  │
    │  │  │  │  │  I   │ R     R │  I  │  │  │
    │  │  │  │  │  N   │ I     I │  N  │  │  │
    │  │  │  │  │  G   │ M     M │  G  │  │  │
    │  │  │  │  │      │ M     M │     │  │  │
    │  │  │  │  │  S   │ E     E │  S  │  │  │
    │  │  │  │  │  T   │ R     R │  T  │  │  │
    │  │  │  │  │  U   │        │  U  │  │  │
    │  │  │  │  │  D   │  DOOR  │  D  │  │  │
    └──────────────────┴─────────┴──────────┘
```

- **Opening width**: 780mm (door 762mm + 9mm clearance per side)
- **King studs**: 2x full-height studs flanking the opening (2052mm)
- **Trimmer studs**: 2x shorter studs supporting the header (~2000mm for a 1981mm door)
- **Header**: Doubled 47x75mm (creating 47x150mm beam) across 780mm span
  - Or single 47x100mm laid flat
- **Door height**: ~1981mm (6'6") standard, or 2032mm (6'8")

### Corner Detail

Use **L-corner** construction at each corner:

```
    Plan view of corner:

    Wall A ──────┐
                 │ 47mm
    ┌────────────┤
    │            │
    │  47x75mm   │ 47x75mm
    │  stud (A)  │ stud (B)
    │            │
    └────────────┤
                 │
    Wall B ──────┘
```

- One full stud from Wall A, one from Wall B, fixed together in an L
- Provides nailing surface for both exterior cladding and interior lining
- Fix with 75mm screws every 400mm along the L-joint

### OSB Sheathing (Racking Resistance)

**Method: 11mm OSB3 sheathing on exterior face of all walls**

```
    ┌───────────────────────────┐
    │                           │
    │   11mm OSB3 sheet         │
    │   nailed to stud faces    │
    │                           │
    │   Entire wall becomes     │
    │   a rigid shear panel     │
    │                           │
    └───────────────────────────┘
```

- **All 4 walls sheathed** with 11mm OSB3 (2440x1220mm sheets)
- Fix with 50mm ring-shank nails: 150mm spacing on edges, 300mm in field
- Leave 2-3mm expansion gap between sheets
- **Sheets needed**: ~7 sheets (see wall areas in Cladding section)
- Far superior racking resistance compared to diagonal bracing
- Also acts as wind/draught barrier before membrane is applied

### Wall-to-Floor Connection

- Sole plates fixed to floor deck with **100mm screws every 400mm**
- First wall erected and temporarily braced with diagonal props
- Adjacent walls connected at corners before removing temporary bracing
- Check plumb with spirit level before final tightening

---

## 3. Roof Design (Mono-Pitch)

### Fall Direction

**Fall toward boundary** (chosen for this build):
- High wall (2146mm) at **front** (away from boundary, door/access side)
- Low wall (2046mm) at **rear** (boundary side)
- Roof slopes down from front toward boundary
- Better internal headroom at the entrance
- Required by planning height constraint (2500mm max within 600mm of boundary)
- Install gutter on low eaves (boundary side) to collect and redirect water
- Downpipe(s) at one or both gable ends, draining to soakaway or water butt

### Roof Geometry

| Parameter | Value |
|-----------|-------|
| Shed width (rafter span direction) | 1600mm |
| Rise (high wall − low wall) | 100mm |
| Pitch angle | 3.6° |
| Rafter span between bearings | ~1603mm |
| Front overhang (high side) | 250mm |
| Rear overhang (low/boundary side) | 150mm |
| Gable overhang (each end) | 125mm |
| **Total rafter cut length** | **~2003mm** |
| Roof width on slope (fascia to fascia) | ~2003mm |
| Roof length (barge to barge) | 3450mm |

### Roof Plan View

```
    ROOF PLAN (looking down onto roof)
    Slope falls from top of diagram (HIGH/front) toward bottom (LOW/boundary)

    ◄─125─►◄───────────────── 3200mm ────────────────────►◄─125─►
    ◄──────────────────────── 3450mm ─────────────────────────────►

    ┌─barge board───────────────────────────────────barge board──┐─┐
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │ 250mm
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │ front
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │ overhang
    ╠═══╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪══════╣─┤ ← HIGH
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │   WALL
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │   (front,
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │   2146mm)
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ 1600mm
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ shed
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ width
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │
    ╠═══╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪══════╣─┤ ← LOW
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │   WALL
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │   (boundary,
    │   R1    R2    R3    R4    R5    R6    R7    R8    R9        │ │   2046mm)
    └─barge board───────────────────────────────────barge board──┘─┘ 150mm rear
                                                                      overhang
    ┊  Rafters (47x100mm C24), 9 total at 400mm centres
    ═  Wall top plates (structure below roof plane)
    │  Fascia boards (22x150mm) at high and low eaves
    R1 and R9 sit flush with outer face of gable walls
    125mm gable overhangs formed by ladder frames (see 3.8)
```

### Cross-Section Through Shed

```
    CROSS-SECTION (viewed from left gable end)

    HIGH WALL (front, 2146mm)                       LOW WALL (boundary, 2046mm)

                    EPDM rubber membrane on 18mm OSB3
                  ╱─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ╲
                ╱     47x100mm rafter        3.6°            ╲
              ╱                                                ╲
    ┌───────╱────────────────────────────────────────────────────╲───────┐
    │FASCIA╱                                                      ╲FASCIA│
    │22x150╱  ▽ bearing                             bearing ▽      ╲22x150│
    └──┬──╱────╗                                        ╔───────────╲──┴──┘
       │ ╱     ║ top plate                    top plate ║            │
       │╱      ╠════════════════════════════════════════╣            │
       │       ║                                        ║            │
       │       ║         S H E D   I N T E R I O R      ║            │
       │       ║                                        ║            │
       │       ║       47x75mm studs @ 400mm c/c        ║            │
  2146 │       ║                                        ║            │ 2046
  mm   │       ║                                        ║            │ mm
       │       ║                                        ║            │
       │       ║                                        ║            │
       │       ╠═══════════ 18mm OSB3 floor ════════════╣            │
       │       ║      47x100mm joists @ 400 c/c        ║            │
       │       ╚════════════════════════════════════════╝            │
       │            ▓▓▓          ▓▓▓          ▓▓▓                   │
       │          blocks       blocks       blocks     ~100mm       │
    ───┴──────────────────── GROUND LEVEL ──────────────────────────┴───

             ◄──►                                          ◄──►
             250mm         ◄──── 1600mm ────►              150mm
             front                                         rear
             overhang                                      overhang
```

### Rafter Design (47x100mm C24 Treated)

- **Spacing**: 400mm centres (aligns with wall studs below)
- **Count**: 3200mm ÷ 400mm + 1 = **9 rafters**
- **Cut from**: 2.4m stock (~397mm offcut per rafter)

#### Rafter Cutting Template

```
    RAFTER TEMPLATE (47x100mm C24 Treated)
    Cut one perfect rafter, test-fit, then use as template for all 9.

    ◄── 250mm ──►◄─────── ~1603mm between bearings ──────►◄── 150mm ──►
    ◄──────────────────────── ~2003mm total ──────────────────────────────►

    PLUMB CUT                                                    TAIL CUT
    (3.6° from                                                   (3.6° from
     vertical)                                                    vertical)
          ╲  ╔══════════════════════════════════════════════╗  ╱
           ╲ ║                                              ║ ╱
            ╲║         47 x 100mm C24 treated rafter        ║╱
             ╚══════════════════════════════════════════════╝

    HIGH END ◄──────────────────────────────────────────► LOW END
    (front wall)                                      (boundary wall)

    Setting out the 3.6° angle:
    - Mark 6mm offset across the 100mm rafter depth
    - Or use a sliding bevel gauge / speed square set to 3.6°
    - At 3.6° the cuts are almost perfectly square

    ┌──────────┐         ┌──────────┐
    │          │ ←6mm    │     6mm→ │
    │  100mm   ╲         ╱   100mm  │
    │          │         │          │
    └──────────┘         └──────────┘
     Plumb cut            Tail cut
     (high end)           (low end)
```

#### Rafter Bearing Detail

```
    RAFTER BEARING - OPTION A: Rafter Clips (RECOMMENDED for DIY)

              ┌──────────────────┐
              │   47x100 rafter  │
              │                  │
    ══════════╧══════════════════╧══════════  ← 47x75 top plate
                    ┌──┐
                    │▓▓│ galvanised rafter clip
                    │▓▓│ (Simpson LCE or similar)
                    └──┘

    Fix clip to top plate: 3x 30mm galv nails per side
    Fix clip to rafter:    3x 30mm galv nails per side
    One clip each side of rafter at each bearing point.
    18 clips total (9 rafters x 2 bearing points).


    RAFTER BEARING - OPTION B: Skew-nailed with housing notch

              ┌──────────────────┐
              │   47x100 rafter  │
              │                  │
              │     ┌────────────┘
              │     │  ← 15-20mm deep notch (housing)
    ══════════╧═════╧════════════════════════  ← 47x75 top plate
                   ╱ ╲   skew-nail 2x 90mm
                  ╱   ╲  ring-shank each side

    The notch sits over the top plate to prevent lateral sliding.
    At 3.6° pitch the sliding force is minimal, but the notch gives
    a positive bearing. Skew-nail both sides for uplift resistance.
```

### High-Wall Eaves Detail (Front)

```
    HIGH-WALL EAVES DETAIL (cross-section, front of shed)

                              ┌─ Roof covering overlaps fascia
                              │  by 25-50mm to form drip edge
                              ▼
                         ╱─ ─ ─ ─ ─ ─
                       ╱ ══════════════  ← 18mm OSB3 roof deck
                     ╱ ────────────────  ← 47x100 rafter
                   ╱
                 ╱   ┌──────────────────┐
               ╱     │  22x150mm fascia  │ nailed to rafter end
             ╱       │                  │ (2x 50mm nails per rafter)
           ╱         └──────────────────┘
         ╱             │                │
                       ◄──── 250mm ────►  front overhang
                       │
    ═══════════════════╤════════════════  ← 47x75 top plate
                       │
    ┬  ────────────────┤                  ← 11mm OSB wall sheathing
    │  ················┤                  ← breathable membrane
    │  ────────────────┤                  ← 19x38 counter batten
    │  ════════════════┘                  ← shiplap cladding
    │
    │   Leave 10-15mm gap between top of cladding
    │   and underside of roof deck for ventilation.
    │   Install eaves vent comb strip across full
    │   3200mm width to keep insects out while
    │   allowing airflow up into roof space.
    ▼
```

### Low-Wall Eaves Detail (Boundary)

```
    LOW-WALL EAVES DETAIL (cross-section, boundary/rear side)

                  ─ ─ ─ ─ ─ ─ ╲
    ══════════════════════════   ╲  ← 18mm OSB3
    ────────────────────────────  ╲ ← 47x100 rafter
                                   ╲
                  ┌─────────────────╲───────────┐
                  │  22x150mm fascia   ╲          │ nailed to rafter end
                  │                     ╲        │
                  └──────────────────────╲───────┘
                  │               drip edge       │
                  ◄────────── 150mm ──────────────►  rear overhang
                  │
    ══════════════╤═══════════════════════════════  ← 47x75 top plate
                  │
    ──────────────┤  ← wall build-up
    ··············┤    (OSB + membrane +
    ──────────────┤     battens + cladding)
    ══════════════┘

    GUTTER mounts to fascia board on this (low) side:
    ┌──────────────────────────────────────────────────────────┐
    │  - Half-round 75mm gutter (adequate for 5.1m² roof)     │
    │  - Brackets at 600-900mm centres along fascia            │
    │  - Fall toward downpipe: 3mm per metre minimum           │
    │  - Downpipe at one or both gable ends                    │
    │  - Drain to soakaway, french drain, or water butt        │
    │  - Roof covering must overhang fascia by 25-50mm         │
    │    so water drips into gutter, not behind it             │
    └──────────────────────────────────────────────────────────┘
```

### Gable Overhang Detail (Ladder Frame)

The 125mm gable overhang at each end is formed by a **ladder frame**:
short outrigger blocks extend from the end rafter, with a fly rafter
at the outer edge. The roof deck spans over this.

```
    GABLE OVERHANG - LADDER FRAME (plan view, looking down)

    ◄── 125mm ──►│
                  │
    fly rafter    │  end rafter (R1 or R9)
    (47x100)      │  (47x100)
    │             │
    │             │         ┐
    ├──outrigger──┤         │
    │   (47x100   │         │
    │    blocks,  │         │  outriggers at
    ├──outrigger──┤         │  ~500mm centres
    │    125mm    │         ├  (4-5 per side)
    │    long)    │         │
    ├──outrigger──┤         │  Fix to end rafter:
    │             │         │  2x 90mm screws each
    │             │         │
    ├──outrigger──┤         │  Fix fly rafter to
    │             │         │  outrigger ends:
    │             │         │  2x 90mm screws each
    ├──outrigger──┤         │
    │             │         ┘
    └─────────────┤
    ▲             │
    barge board   │
    (22x150mm)    │
    nails to      │
    outer face    │
    of fly rafter │


    GABLE OVERHANG - SECTION (looking along rafter length)

                    18mm OSB3 roof deck spans over
                  ┌─────────────────────────────┐
                  │                              │
    ┌─────────────┤             ┌────────────────┤
    │ fly rafter  │  outrigger  │  end rafter    │
    │  47x100     │   47x100    │   47x100       │
    └─────────────┤  (125mm)    └────────────────┤
    │             │             │                 │
    │ barge board │             │                 │
    │ 22x150      │             │                 │
    └─────────────┘             │                 │

    ◄── 125mm ───►              │
      overhang           gable wall below
```

### Fascia and Barge Boards

```
    FASCIA & BARGE LAYOUT (3D view, front-left corner)

                            barge board L
                           ╱ (22x150mm, ~2003mm long)
                          ╱
                  ┌──────╱────────────────────────────────────────┐
                 ╱│     ╱                                         │
                ╱ │    ╱   R O O F   D E C K                     │
              ╱   │   ╱     (18mm OSB3)                          │
    FASCIA  ╱     │  ╱                                           │ FASCIA
    (high) ╱      │ ╱                                            │ (low)
    22x150 ╱      │╱                                             │ 22x150
    ~3450mm       │                                              │ ~3450mm
    long          │                                              │ long
                  │                                              │
                  └──────────────────────────────────────────────┘
                            barge board R
```

- **Fascia boards** (high and low eaves): 22x150mm sawn treated
  - Length: ~3450mm each (3200mm wall + 2x 125mm gable overhangs)
  - Cut from: 3.6m stock (150mm offcut each)
  - Fixed to rafter ends: 2x 50mm galv nails per rafter position
  - Low fascia carries the gutter brackets
  - High fascia is the "drip edge" where roof covering wraps over
- **Barge boards** (gable ends): 22x150mm sawn treated
  - Length: ~2003mm each (along slope from high fascia to low fascia)
  - Cut from: 2.4m stock (~397mm offcut each)
  - Fixed to outer face of fly rafters: 50mm galv nails at 300mm centres
  - 2 boards total (one per gable end)

### Roof Deck

```
    ROOF DECK LAYOUT (18mm OSB3, 2440x1220mm sheets)
    View from above, 3 sheets needed

    HIGH (front) ──────────────────────────────────── LOW (boundary)

    ◄──────────────────── 3450mm ─────────────────────────────►

    ┌──────────────┬──────────────┬───────────────────┐ ─┐
    │              │              │                    │  │
    │   Sheet 1    │   Sheet 2    │    Sheet 3         │  │ ~2003mm
    │  2003x1220   │  2003x1220   │   2003x1010       │  │ (on slope)
    │              │              │   (ripped to fit)  │  │
    │              │              │                    │  │
    └──────────────┴──────────────┴───────────────────┘ ─┘

    ◄── 1220mm ───►◄── 1220mm ───►◄── 1010mm ────►

    Sheets run with long edge along slope (high to low eaves).
    Cut from 2440mm to ~2003mm (save ~437mm offcuts).
    Sheet 3: rip from 1220mm to ~1010mm width.
    Stagger sheet joints by half a rafter bay where possible.
    Fix: 40-50mm ring-shank nails, 150mm on edges, 300mm in field.
    Leave 2-3mm expansion gap between all sheets.

    *** CRITICAL: Cover with roofing material SAME DAY ***
    *** OSB3 swells rapidly if exposed to rain.         ***
```

### Roof Build-Up (Layers)

```
    ROOF BUILD-UP (cross-section through roof, not to scale)

    ┌──────────────────────────────────────────┐
    │  EPDM rubber membrane                    │  ~1-2mm
    ├──────────────────────────────────────────┤
    │  18mm OSB3 structural roof deck          │  18mm
    ├──────────────────────────────────────────┤
    │  47x100mm C24 rafters @ 400mm c/c        │  100mm
    ├──────────────────────────────────────────┤
    │  47x75mm wall top plate                  │  47mm
    └──────────────────────────────────────────┘

    Total roof build-up above top plate: ~120mm

    No breather membrane needed under EPDM.
```

### Roof Covering: EPDM Rubber Membrane

- **Type**: Single-ply EPDM (ethylene propylene diene monomer) rubber
- **Lifespan**: 30-50 years
- **Min pitch**: 1° (our 3.6° is well above)
- **DIY ease**: Easy - single sheet, no joints
- **Cost**: ~£137 for ClassicBond kit (not on materialsmarket.com)

### EPDM Installation Detail

```
    EPDM INSTALLATION (single-piece membrane)

    ┌──────────────────────────────────────────────┐
    │                                              │
    │   EPDM membrane (single sheet)               │
    │   Order size: roof deck + 150mm all round    │
    │   for edge wrapping (~2300mm x 3750mm)       │
    │                                              │
    │   ┌──────────────────────────────────────┐   │
    │   │         18mm OSB3 deck               │   │
    │   │                                      │   │
    │   │   1. Clean deck (sweep all debris)   │   │
    │   │   2. Apply EPDM adhesive to deck     │   │
    │   │   3. Let go tacky (per mfr spec)     │   │
    │   │   4. Roll out membrane, position     │   │
    │   │   5. Press from centre outward       │   │
    │   │   6. Fold edges over all fascias     │   │
    │   │   7. Fix with termination bar        │   │
    │   │   8. Seal all edges with sealant     │   │
    │   │                                      │   │
    │   └──────────────────────────────────────┘   │
    │                                              │
    │   ← 150mm overhang for wrapping edges        │
    └──────────────────────────────────────────────┘

    No joints or overlaps needed at this roof size.
    Single-piece EPDM gives the best waterproofing.
    Typical EPDM kit for this size: ~£80-120 inc. adhesive + trims.
```

---

## 4. Cladding

### Wall Build-Up (outside to inside)

```
    Cross-section through wall:

    Shiplap cladding ─── │████│  25mm
    Counter batten ───── │░░│    47mm cavity (ventilated)
    Breathable membrane ─ ││     ~0.5mm
    11mm OSB3 ─────────── │██│   11mm
    47x75mm stud frame ── │    │ 75mm
                          │    │
```

1. **47x75mm stud frame** - structural
2. **11mm OSB3 sheathing** - racking resistance + draught barrier
3. **Breathable membrane** - wind/rain protection, allows vapour out
4. **47x50mm counter battens** - creates ventilated cavity, cladding fixing
5. **Shiplap cladding** - weather protection + appearance

The ventilated cavity behind the cladding is key - moisture that gets past the cladding drains down and air circulation dries everything out. This significantly extends cladding lifespan.

### Breathable Membrane

- **Tyvek Housewrap or equivalent** stapled/tacked over OSB sheathing
- Start at bottom, work upward, overlap horizontal joints by 100mm
- Tape all seams with membrane tape
- Wrap around corners (don't butt-join at corners)
- Prevents wind-driven rain reaching OSB while allowing vapour to escape outward

### Counter Battens (19x38mm Sawn Treated)

- **Vertical battens** fixed through membrane into studs
- Positioned at stud locations (400mm centres) - screw through into studs
- Fix with 45mm screws into each stud
- Creates ~19mm ventilated drainage cavity (sufficient for airflow and drainage)
- **Count**: 20 battens (cut from 10 x 4.8m lengths - each gives 2 battens)
- Open at top and bottom to allow air flow through cavity

### Cladding: 25x150mm Treated Shiplap

- **Orientation**: Horizontal (tongues up, grooves down - sheds water)
- **Profile**: Interlocking shiplap boards, pressure-treated
- **Finished coverage**: ~144mm per board (25x150mm)
- **Price**: £3.26/m from materialsmarket.com

### Wall Areas

| Wall | Width | Height (avg) | Area | Less Openings | Net Area |
|------|-------|-------------|------|---------------|----------|
| High wall (front) | 3200mm | 2146mm | 6.87m² | Door ~1.5m² | **5.37m²** |
| Low wall (rear) | 3200mm | 2046mm | 6.55m² | None | **6.55m²** |
| Gable end L | 1600mm | 2096mm avg | 3.35m² | None | **3.35m²** |
| Gable end R | 1600mm | 2096mm avg | 3.35m² | None | **3.35m²** |
| **Total** | | | | | **18.62m²** |

Add 10% for waste and cutting: **~20.5m²**

### Board Quantities (25x150mm / 144mm coverage)

- Linear metres needed: 20.5m² ÷ 0.144m = **~142 linear metres**
- At materialsmarket.com: 25x150mm treated shiplap @ £3.26/m
- Sold per metre in random lengths, or fixed-length boards in 2.4m or 3.6m

### Cladding Fixing

- **50mm stainless steel ring-shank nails** or 50mm stainless screws
- 1 fixing per counter batten per board (every 400mm along each board)
- **Use stainless steel** - galvanised will eventually rust and stain the timber

### Corner Trim

- 47x50mm treated timber at each external corner
- Covers butt-joint ends of cladding boards
- Fixed with 50mm stainless nails through into corner studs

---

## 5. Door

### Option A: Buy Pre-Made Ledge & Brace Door
- 762mm (2'6") framed ledge & brace external door: ~£79-£128
- **Not available on materialsmarket.com** - source from door specialist or Wickes/B&Q

### Option B: Build from Timber + T&G Boards (Cheaper)
- T&G boards for face: ~£20-30
- 47x100mm ledges and braces: ~£10-15
- Hinges, handle, bolt: ~£25-35
- **Total DIY door**: ~£55-80

### Hardware
- 3x heavy-duty tee hinges (300-450mm): ~£12-15
- Rim lock or gate handle set: ~£10-15
- 2x tower bolts (top and bottom): ~£6-12

---

## 6. Ventilation & Moisture Management

### Underfloor
- **100mm clearance** between ground and floor frame (constrained by 2500mm height limit)
- Foundation blocks/screws elevate the base frame
- Open sides allow air circulation (no solid skirting)
- DPM under gravel prevents ground moisture rising

### Eaves Ventilation
- **Eaves vent comb** along high eaves (full 3200mm length): ~£8-12
- Allows hot/humid air to escape from under roof

### Wall Ventilation
- 2-3x louvered wall vents (150x100mm) near floor on opposite wall from eaves vent
- Creates stack-effect airflow: cool air in low, warm air out high
- Cost: ~£5-10 each

### Anti-Condensation
- **Breathable membrane + ventilated cavity** on walls (standard in this build)
- No breather membrane needed under EPDM roof
- Leave cladding 25mm above ground/DPM level (prevents wicking)
- Treat ALL cut timber ends with end-grain preservative
- Stain/paint cladding within 6 months of installation

### Wood Treatment
- All structural timber: Factory pressure-treated (tanalised)
- Cut ends: Brush-on end-grain preservative (Barrettine or similar)
- Cladding: 2 coats exterior wood stain (Cuprinol, Ronseal)
- Re-coat every 3-5 years
- **Note**: Wood treatment products not available on materialsmarket.com - source from
  Screwfix, B&Q, or Toolstation
