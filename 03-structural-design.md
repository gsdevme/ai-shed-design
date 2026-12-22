# Structural Design

## Timber Sizes Reference

| Common Name | Nominal | Actual Finished | Use |
|-------------|---------|-----------------|-----|
| 4x2 | 100x50mm | **47x100mm** | Floor joists, rafters, perimeter frame |
| 3x2 | 75x50mm | **47x75mm** | Wall studs, sole/top plates, door frame |
| - | 19x38mm | **19x38mm** | Counter battens, diagonal bracing |
| 2x2 | 50x50mm | **47x50mm** | Temporary props |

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

- **Long sides**: 2x 3200mm lengths (cut from 3.6m stock, 400mm offcuts)
- **Short ends**: 2x 1506mm lengths (two per 3.6m length)
  - Width = 1600mm - (2 x 47mm) = 1506mm (short ends sit between long sides)
- **Corner joints**: Butt joint with 2x M10x100mm coach screws per corner, heads
  counterbored flush so that the wall sheathing sits flat
  OR 4x 100mm structural screws per corner
- **Support**: Blocks under both long sides at 800mm centres (see [02-foundations.md](02-foundations.md))

### Internal Joists (47x100mm C24 Treated)

- **Direction**: Across the 1600mm width (shorter span)
- **Spacing**: 400mm centres (o.c.)
- **Count**: 3200mm ÷ 400mm = 8 spaces → **7 intermediate joists** (plus 2 perimeter = 9 total)
- **Length**: 1506mm each (cut two per 3.6m length; two will NOT fit in a 3.0m length)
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

- **Row**: Single central row at mid-span (~800mm from each long side), 8 noggins
- **Material**: 47x100mm offcuts (~353mm between joists; end bays are shorter, cut to suit)
- **Installation**: Stagger left/right of centre line for easier fixing
- **Fixing**: 2x 80mm screws each end

### Joist-to-Frame Connection

**Recommended: Joist hangers** (47mm minor/mini joist hangers)
- Easier for DIY, guaranteed strength
- 14 hangers needed (7 joists x 2 ends)
- Alternative: Skew-nail 2x 90mm nails each side

### Floor Deck

- **Material**: 18mm OSB3 structural board (2440x1220mm sheets)
- **Sheets needed**: 3 sheets, cut to 1200, 1200 and 800mm wide x 1600mm long
- **Layout**: Joints at 1200mm and 2400mm, so both edges land on the centre of a joist
- **Fixing**: 50mm screws, 150mm spacing on edges, 300mm in field
- **Expansion gap**: 2-3mm between sheets
- **Optional**: Apply PVA glue to joist tops before fixing deck for added rigidity

---

## 2. Wall Frame Design

### Wall Heights

| Wall | Height (floor deck to top of top plate) | Stud Length (minus plates) |
|------|----------------------------------------|---------------------------|
| **Front wall** (garden side, door) | 2280mm | 2186mm |
| **Rear wall** (boundary side) | 1980mm | 1886mm |
| **Gable ends** | Tapered to suit rafter underside | 1890-2166mm |

Stud length = Wall height - (2 x 47mm plates) = height - 94mm. Clear height is about 1980mm
under the rafters at the rear wall and 2280mm at the front.

> The rear of the shed is constrained by the 2500mm limit within 1m of the boundary.
> See [01-planning-regulations.md](01-planning-regulations.md) for the calculation.

### Wall Framing (47x75mm C24 Treated)

**Stud spacing: 400mm centres** on all walls.

#### Front Wall (3200mm long, 2280mm high)

- **Studs**: 400mm grid. The door replaces the studs at 1200, 1600 and 2000mm, leaving
  6 regular studs plus 2 king studs, all 2186mm (cut from 2.4m stock)
- **Plates**: 2x 3200mm (cut from 3.6m stock)

#### Rear Wall (3200mm long, 1980mm high)

```
    ◄──────────────── 3200mm ────────────────►

    ┌─TOP PLATE (47x75mm)────────────────────┐  ▲
    │    │    │    │    │    │    │    │     │  │
    │    │    │    │    │    │    │    │     │  1980mm
    │    │    │    9 studs @ 400mm c/c │     │  │
    │    │    │    │    │    │    │    │     │  │
    └─SOLE PLATE (47x75mm)───────────────────┘  ▼
```

- **Studs**: 9 at 400mm centres, 1886mm (cut from 2.4m stock)
- **Plates**: 2x 3200mm (cut from 3.6m stock)

#### Gable End Walls (fit between the front and rear walls)

```
                          ┌─ front wall
      sloping top plate ╱ │
                     ╱  │ │
                  ╱  │  │ │
     rear ─┐   ╱  │  │  │ │
     wall  │╱  │  │  │  │ │
           │   │  │  │  │ │   5 studs per gable
           └──────────────┘
           ◄─── 1450mm ───►
```

- **Sole plate**: 1450mm = 1600mm - (2 x 75mm wall thickness)
- **Top plate**: ~1478mm along the slope, ends cut at ~11.1°
- **5 studs per gable**: one at each end and three on the 400mm grid

| Stud centre from outer face of rear wall | 98mm | 400mm | 800mm | 1200mm | 1502mm |
|------------------------------------------|------|-------|-------|--------|--------|
| Length at stud centreline | 1890mm | 1949mm | 2028mm | 2106mm | 2166mm |

Cut the tops at ~11.1°. The gable top plate must line up with the underside of the end
rafter, so lay the studs out at full size on the deck and check the slope before cutting them
all.

### Door Opening (762x1981mm door)

The door is **centred in the front wall**, leaving a full-sheet sheathing panel each side.

```
    ┌───────────────── TOP PLATE ─────────────────┐
    │   │   │   K│   cripples (147mm)    │K   │   │
    │   │   │   K├────── HEADER ─────────┤K   │   │
    │   │   │   K│T                     T│K   │   │
    │   │   │   K│T                     T│K   │   │
    │   │   │   K│T   780 x ~1992mm      T│K   │   │
    │   │   │   K│T      opening        T│K   │   │
    └── SOLE ─────┘                     └── SOLE ─┘
        1210mm    ◄────── 780mm ───────►   1210mm
```

- **Opening**: 780mm wide (762mm door + 9mm each side) x ~1992mm high above the floor deck
- **King studs**: 2x full-height (2186mm), **874mm apart** (780mm + 2 trimmers)
- **Trimmer studs**: 2x **1945mm**, standing on the sole plate inside the king studs
- **Header**: 2x 47x75mm, 874mm long, **laid flat and stacked** (94mm high x 75mm deep, so it
  stays flush with the wall)
- **Cripples**: 147mm above the header, at the 400mm grid positions
- **Sole plate**: Cut out between the trimmers once the wall is fixed down
- **Check**: 47 + 1945 + 94 + 147 + 47 = 2280mm wall height

Measure the actual door before cutting the trimmers.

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
- Fix with 80mm screws every 400mm along the L-joint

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

- **All 4 walls sheathed** with 11mm OSB3 (2440x1220mm sheets), vertical
- **Fit before the roof goes on**: until then the walls rely on temporary bracing
- Run sheets down over the **118mm floor frame and deck edge** and nail into both. This ties
  the walls to the floor
- Fix with 50mm ring-shank nails: 150mm spacing on edges, 300mm in field. Use 50mm exterior
  screws where the rear sheets meet the floor frame, as there is little room to swing a hammer
- Leave 2-3mm expansion gap between sheets
- Also acts as wind/draught barrier before membrane is applied

| Wall | Panels (width) | Height | Joints land on |
|------|----------------|--------|----------------|
| Front | 1210 + 1210, plus 780mm strip above door | 2388mm | Panel edges end at the opening |
| Rear | 1200 + 1200 + 800 | 2073mm | Studs at 1200 and 2400mm |
| Gable (each) | 400 (rear) + 1200 (front) | Tapered, up to ~2393mm | Stud at 400mm |

**Sheets needed: 8.** Front 2, rear 3, gables 2, and one for the second 400mm gable strip and
the strip above the door. The first 400mm strip comes from the third rear sheet.

The rear sheets stop 25mm below the top of the plate. The rafters slope down past the outer
face of the wall, so sheathing level with the plate would hold them up. The clearance is only ~8mm, so do not cut
the rear birdsmouths more than 20mm deep.

### Wall-to-Floor Connection

- Sole plates fixed through the deck into the frame with **100mm screws every 400mm**
- Each wall held with props as it is raised
- Adjacent walls connected at corners and checked for plumb
- **Temporary bracing stays until all four walls are sheathed**

### Hold-Down to Ground

- 6 ground anchors with galvanised straps screwed to the floor frame: one near each corner
  and one mid-way along each long side
- Not needed with ground screws, provided the frame is bolted to the screw brackets

---

## 3. Roof Design (Mono-Pitch)

### Fall Direction

**Fall toward rear boundary**:
- Front wall (2280mm) is on the garden side, with the door
- Rear wall (1980mm) is on the boundary side
- Keeps the lowest part of the shed inside the 1m strip where the 2500mm limit applies
- Better headroom at the entrance
- Install gutter on the rear eaves to collect and redirect water
- Downpipe at one or both gable ends, draining to soakaway or water butt

### Roof Geometry

| Parameter | Value |
|-----------|-------|
| Rise (front wall − rear wall) | 300mm |
| Horizontal run between bearing points | 1525mm |
| Pitch angle | ~11.1° |
| Front overhang (horizontal) | 250mm |
| Rear overhang (horizontal) | 150mm |
| Gable overhang (each end) | 125mm |
| **Rafter length on slope** | **~2038mm** (allow ~2060mm of stock for the angled cuts) |
| Roof length (outside fly rafters) | 3450mm |

The run is 1525mm, not 1600mm, because each rafter bears on the inner edge of the rear plate
and the outer edge of the front plate.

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
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │   2280mm)
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ 1600mm
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ shed
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │ width
    ║   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      ║ │
    ╠═══╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪═════╪══════╣─┤ ← LOW
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │   WALL
    │   ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊     ┊      │ │   (boundary,
    │   R1    R2    R3    R4    R5    R6    R7    R8    R9        │ │   1980mm)
    └─barge board───────────────────────────────────barge board──┘─┘ 150mm rear
                                                                      overhang
    ┊  Rafters (47x100mm C24), 9 total at 400mm centres
    ═  Wall top plates (structure below roof plane)
    │  Fascia boards (22x150mm) at high and low eaves
    R1 and R9 sit flush with outer face of gable wall frames
    125mm gable overhangs formed by ladder frames (see Gable Overhang Detail)
```

### Cross-Section Through Shed

```
    CROSS-SECTION (not to scale)

    FRONT                                              REAR (boundary side)

    ╲▔▔─── EPDM on 18mm OSB3
     fascia ▔▔───___  47x100mm rafter, ~11.1°
       ┌──┐         ▔▔───___
       │▓▓│ top plate       ▔▔───___
       │  │                         ▔▔┌──┐───___
       │  │                           │▓▓│      ▔▔ fascia + gutter
       │  │      SHED INTERIOR        │  │
  2280 │  │      1450mm clear         │  │ 1980
  mm   │  │                           │  │ mm
       │  │                           │  │
       ├──┴───── 18mm OSB3 floor ─────┴──┤
       │      47x100mm joists @ 400      │
       └─────────────────────────────────┘
        ▓▓▓                           ▓▓▓     150mm clearance
    ─────────────────── GROUND ──────────────────────────────

    ◄250►◄─────────── 1600mm ───────────►◄150►
```

### Rafter Design (47x100mm C24 Treated)

- **Spacing**: 400mm centres (aligns with wall studs below)
- **Count**: 3200mm ÷ 400mm + 1 = **9 rafters**
- **Cut from**: 2.4m stock (~340mm offcut per rafter)
- **Plus 2 fly rafters**, same length, for the gable overhangs: 11 lengths in total

#### Rafter Cutting Template

```
    Cut one rafter, test-fit, then use it as the template for the rest.

    ◄─ 250 ─►◄────────── 1600mm ──────────►◄─ 150 ─►   (horizontal)
    ◄──────────────── ~2038mm on slope ──────────────►

    Setting out ~11.1°:
    - Slope is 300mm rise in 1525mm run (about 1 in 5)
    - Plumb cuts: 20mm offset across the 100mm rafter depth
```

#### Rafter Bearing: Birdsmouth Plus Clip

At ~11.1° an uncut rafter would sit on one edge of each plate. Cut a shallow birdsmouth so it
bears on the full 75mm:

```
        rafter  ___───▔▔▔
        ___───▔▔▔
        ▔▔▔▔▔▔▔▔▔▔▔│          ← level seat cut, 75mm long
        ┌──────────┤ ~15mm    ← vertical heel cut, 15mm deep
        │ 47x75    │
        │ top plate│
        └──────────┘
```

- **Seat**: 75mm, level when the rafter is in place
- **Heel**: ~15mm at the downhill edge of the plate, leaving ~85mm of rafter depth
- **Fixing**: one galvanised rafter clip per bearing (**18 total**), using 30mm galvanised
  square-twist nails in every hole, plus one 100mm screw skewed through the opposite side
- The clips resist wind uplift, so do not leave them out

### Eaves Details (Front and Rear)

The rafters sit on the plates, which leaves ~100mm high openings between them. Close each one
with a block that stops just short of the roof deck, so air passes but birds and driven rain
do not.

```
    REAR EAVES (section between two rafters, not to scale)

       inside                       outside (boundary)

    ═══════════════ 18mm OSB3 roof deck ═══════════════╗
              12-21mm gap, meshed  ─►  ░               ║ fascia
                        ┌──────┐ ░                     ║ + gutter
                        │ block│ ░ ◄ mesh, then        ║
                        │47x75 │ │   membrane below    ║
                        │      │ │   the gap
                  ┌─────┴──────┤ │
                  │ top plate  │ │
                  │   47x75    │█│┃▓  ◄ OSB, batten and cladding
                  └────────────┤█│┃▓    all stop below the rafters
                      stud     │█│┃▓
```

- **Blocks**: 16 pieces of 47x75mm, one between each pair of rafters at each eaves. Stand them
  75mm high on the plate, flush with its **outer** face. 12 are ~353mm long and the 4 in the
  end bays ~330mm; measure each one
- **Source**: offcuts of the wall studs (9 rear, 6 gable) and the header length
- **Fixing**: 2x 100mm screws down through each block into the plate. Fit the rafter clips on
  the inner face so they do not clash
- **Mesh**: 100mm strips of stainless or aluminium insect mesh, stapled to the outer face of
  the blocks and trapped under the roof deck. Fit it before the deck
- **Membrane**: lap it up from the wall onto the block, stopping below the gap

| Height above floor deck, or gap | Size |
|---------------------------------|------|
| Top of rear sheathing | 1955mm |
| Top of rear battens | 1950mm |
| Top of rear cladding | 1945mm |
| Top of front sheathing, battens and cladding | 2270mm |
| Gap above rear blocks | ~12-21mm |
| Gap above front blocks | ~18-27mm |

The front layers stop 10mm below the plate, so that a slightly deep birdsmouth cannot bring the
rafters down on them. The gap at each block is widest at its front (garden) side, because the deck slopes.

**Gables** need no blocks: the sloping plate meets the underside of the end rafter. Stop the
sheathing ~5mm below the top of that plate, lap the membrane onto the end rafter, and stop the cladding
and trim ~10mm below the ladder frame.

**Gutter** (rear only):
- 75mm half-round, on brackets at 600-900mm centres along the fascia
- Fall at least 3mm per metre toward a downpipe at one or both gable ends
- Drain to a soakaway, french drain or water butt
- The roof covering must overhang the fascia by 25-50mm so water drips into the gutter

### Gable Overhang Detail (Ladder Frame)

The 125mm gable overhang at each end is formed by a **ladder frame**:
short outrigger blocks extend from the end rafter, with a fly rafter
at the outer edge. The roof deck spans over this.

```
    GABLE OVERHANG - LADDER FRAME (plan view, looking down)

    ◄── 125mm ──►│   = 47mm fly rafter + 78mm outrigger
                  │
    fly rafter    │  end rafter (R1 or R9)
    (47x100)      │  (47x100)
    │             │
    ├──outrigger──┤         ┐
    │   (47x100   │         │  outriggers at
    ├──outrigger──┤         │  ~500mm centres
    │    blocks,  │         ├  (5 per side)
    ├──outrigger──┤         │
    │    78mm     │         │  Fix with 2x 100mm screws
    ├──outrigger──┤         │  through each rafter, at
    │    long)    │         │  different heights each side
    ├──outrigger──┤         ┘
    │             │
    ▲
    barge board (22x150mm) nails to outer face of fly rafter


    GABLE OVERHANG - SECTION (looking along rafter length)

    ┌───────────────────────────────────────┐
    │        18mm OSB3 roof deck            │
    ├──────┬──────────────┬─────────────────┤
    │ fly  │  outrigger   │  end rafter     │
    │ 47mm │    78mm      │    47mm         │
    └──────┴──────────────┼─────────────────┤
    ◄────── 125mm ───────►│ gable wall below│
```

### Fascia and Barge Boards

- **Fascia boards** (front and rear eaves): 22x150mm sawn treated
  - Length: ~3450mm each (3200mm wall + 2x 125mm gable overhangs), cut from 3.6m stock
  - Fixed to rafter ends: 2x 80mm exterior screws per rafter position, pre-drilled. Nails
    grip poorly in end grain
  - Top edge level with the top of the roof deck
  - Rear fascia carries the gutter brackets
- **Barge boards** (gable ends): 22x150mm sawn treated
  - Length: ~2085mm each (rafter length + both fascia thicknesses, covering the fascia ends)
  - Cut from 2.4m stock
  - Fixed to outer face of fly rafters: 50mm galv nails at 300mm centres

### Roof Deck

```
    ROOF DECK LAYOUT (18mm OSB3, long edges across the rafters, 4 sheets)

    ◄──────────────────── 3450mm ─────────────────────►
    ┌────────────────────────────────┬──────────────────┐ ─┐ HIGH (front)
    │  A: 2125 x 1220                │ B: 1325 x 1220   │  │
    │                                │                  │  │ ~2038mm
    ├───────────────────┬────────────┴──────────────────┤  │ on slope
    │  C: 1325 x ~815   │ D: 2125 x ~815                │  │
    └───────────────────┴───────────────────────────────┘ ─┘ LOW (rear)
                        ▲            ▲
                   joint over R4   joint over R6
```

- **Orientation**: Long edges run **across** the rafters, the strong direction for OSB
- **End joints**: Over R4 (1200mm) and R6 (2000mm), staggered between rows
- **Row joint**: Support with 8 noggins (47x100mm, ~353mm) between rafters, 1220mm down the
  slope from the front edge
- **Sheets needed**: 4 (each piece needs its own sheet)
- **Fixing**: 50mm screws, 150mm on edges, 300mm in field
- Leave 2-3mm expansion gap between all sheets
- **CRITICAL**: Cover with roofing material the SAME DAY. OSB3 swells if exposed to rain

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

    Total roof build-up above rafter underside: ~122mm vertically

    No breather membrane needed under EPDM.
```

### Roof Covering: EPDM Rubber Membrane

- **Type**: Single-ply EPDM (ethylene propylene diene monomer) rubber
- **Lifespan**: 30-50 years
- **Min pitch**: 1° (our ~11.1° is well above)
- **DIY ease**: Easy - single sheet, no joints
- **Size**: 2.4m x 3.8m minimum. A 3m x 3.05m kit is too short for this roof
- **Cost**: ~£160 estimate (not on materialsmarket.com); get a quote for the correct size

### EPDM Installation Detail

```
    EPDM INSTALLATION (single-piece membrane)

    ┌──────────────────────────────────────────────┐
    │                                              │
    │   EPDM membrane (single sheet)               │
    │   Order size: roof deck + 150mm all round    │
    │   for edge wrapping (2.4m x 3.8m minimum)    │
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
    Budget ~£160 inc. adhesive + trims (estimate).
```

---

## 4. Cladding

### Wall Build-Up (outside to inside)

```
    Cross-section through wall:

    Shiplap cladding ─── │████│  25mm
    Counter batten ───── │░░│    19mm cavity (ventilated)
    Breathable membrane ─ ││     ~0.5mm
    11mm OSB3 ─────────── │██│   11mm
    47x75mm stud frame ── │    │ 75mm
                          │    │
```

1. **47x75mm stud frame** - structural
2. **11mm OSB3 sheathing** - racking resistance + draught barrier
3. **Breathable membrane** - wind/rain protection, allows vapour out
4. **19x38mm counter battens** - creates ventilated cavity, cladding fixing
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
- Fix with **70mm exterior screws** every 400mm: 19mm batten + 11mm OSB leaves ~40mm in the stud
- Creates ~19mm ventilated drainage cavity (sufficient for airflow and drainage)
- **Count**: 31 battens (8 front, 9 rear, 7 per gable), cut from 16 x 4.8m lengths, plus
  offcuts above the door
- Each gable has 5 battens on its own studs and one at each corner, fixed into the end stud of
  the front or rear wall. The corner battens carry the board ends and the trim. Pre-drill their
  screws ~15mm in from the outer face of the frame, clear of both the stud and batten edges
- Open at top and bottom to allow air flow; fit insect mesh at both

### Cladding: 25x150mm Treated Shiplap

- **Orientation**: Horizontal (tongues up, grooves down - sheds water)
- **Profile**: Interlocking shiplap boards, pressure-treated
- **Finished coverage**: ~144mm per board (25x150mm)
- **Price**: £3.26/m from materialsmarket.com

### Extent

Cladding runs from the **bottom of the floor frame** (150mm above ground) to just below the
rafters. Do not take it lower: that would block underfloor airflow and put the boards in the
splash zone. Do not notch it around the rafters: see [Eaves Details](#eaves-details-front-and-rear).

### Wall Areas

| Wall | Width over cladding | Height | Net Area |
|------|---------------------|--------|----------|
| Front | 3310mm | 2388mm | 6.35m² (less 1.55m² door) |
| Rear | 3310mm | 2063mm | 6.83m² |
| Gables (two) | 1660mm | 2248mm avg | 7.46m² |
| **Total** | | | **~20.6m²** |

### Board Quantities (25x150mm / 144mm coverage)

- With 10% waste: ~22.7m² ÷ 0.144m = **~158 linear metres** @ £3.26/m
- Sold per metre in random lengths, or fixed-length boards in 2.4m or 3.6m

### Cladding Fixing

- **65mm stainless steel ring-shank nails**, which pass through the board, batten and OSB
- 1 fixing per counter batten per board (every 400mm along each board)
- **Use stainless steel** - galvanised will eventually rust and stain the timber

### Corner Trim

- Front and rear boards run the full 3310mm. Gable boards are **1660mm long** and butt against
  the back of them
- Each corner is covered by an L of two 22mm boards: a 75mm piece on the gable face and a
  ~72mm piece on the front or rear face, lapping the edge of the first
- Rip both from one 2.4m length of 22x150mm per corner; treat the ripped edges
- Fix with 65mm stainless ring-shank nails every 400mm. The gable piece goes through the board
  into the corner batten; the front or rear piece goes into the edge of the gable piece
- Trim projects 22mm beyond the cladding, leaving ~523mm to the boundary at the rear corners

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
- **150mm clearance** between ground and floor frame
- Foundation blocks/screws elevate the base frame
- Cladding stops at the bottom of the frame, so all sides stay open (no solid skirting)
- Permeable fabric and gravel below, with no polythene sheet to hold water

### Eaves Ventilation
- A meshed gap above the blocks between the rafters, at both eaves
  (see [Eaves Details](#eaves-details-front-and-rear))
- Allows hot/humid air to escape from under roof

### Wall Ventilation
- 2-3x louvred wall vents (150x100mm) low in the rear wall, centred ~275mm above the deck and
  midway between studs
- Framed with 47x75mm noggins above and below, and flashed to the membrane, **before** the
  cladding goes on
- Creates stack-effect airflow: cool air in low, warm air out high
- Cost: ~£5-10 each

### Anti-Condensation
- **Breathable membrane + ventilated cavity** on walls (standard in this build)
- No breather membrane needed under EPDM roof
- Keep cladding ~150mm above ground (bottom of the floor frame)
- Treat ALL cut timber ends with end-grain preservative
- Stain/paint cladding within 6 months of installation

### Wood Treatment
- All structural timber: Factory pressure-treated (tanalised)
- Cut ends: Brush-on end-grain preservative (Barrettine or similar)
- Cladding: 2 coats exterior wood stain (Cuprinol, Ronseal)
- Re-coat every 3-5 years
- **Note**: Wood treatment products not available on materialsmarket.com - source from
  Screwfix, B&Q, or Toolstation
