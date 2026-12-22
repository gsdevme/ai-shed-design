# Garden Shed Project - Overview

## Project Summary

A timber-framed garden shed designed to comply with Scottish permitted development
regulations. The rear wall is 600mm from the rear boundary; both side boundaries are
more than 8m away.

## Key Requirements

| Requirement | Specification |
|-------------|--------------|
| **Frame dimensions** | 3200mm x 1600mm (10'6" x 5'3") |
| **Overall dimensions over cladding** | ~3310mm x 1710mm |
| **Overall dimensions over corner trim** | ~3354mm x 1754mm |
| **Internal dimensions (between studs)** | 3050mm x 1450mm (10'0" x 4'9") |
| **Minimum internal width** | 1200mm (3'11") - exceeded at 1450mm |
| **Frame footprint** | 5.12m² (~5.7m² over cladding) |
| **Roof type** | Mono-pitch (pent), ~11°, falling to the rear |
| **Rear boundary distance** | 600mm from frame (~545mm from cladding, ~523mm from corner trim) |
| **Side boundary distance** | 8m+ both sides |
| **Door** | Single, 762mm x 1981mm (2'6" x 6'6"), centred in front wall |
| **Base frame** | 4x2 / 47x100mm treated C24 |
| **Wall framing** | 3x2 / 47x75mm treated C24 |
| **Foundation** | 10 deck blocks plus ground anchors (no concrete pour) |
| **Height limit** | 2500mm for any part within 1m of a boundary; 4000mm elsewhere |
| **Ground clearance** | 150mm |

## Design Heights (Mono-Pitch)

```
     FRONT (door, garden side)          REAR (boundary side)

     2280mm ─┐╲
             │  ╲
             │     ╲      ~11° pitch
             │        ╲
             │           ╲
             │              ╲┌─ 1980mm
             │               │
             │               │
     ════════╧═══════════════╧════  floor deck
             ◄──── 1600mm ───►      ◄─ 600mm ─► boundary
```

Wall heights are measured from the floor deck to the top of the top plate:
- **Front wall**: 2280mm (studs 2186mm)
- **Rear wall**: 1980mm (studs 1886mm), about 6'6" to the underside of the rafters
- **Roof fall**: 300mm over the 1525mm between rafter bearings = ~11.1°

### Height Compliance Check

| Location | Height above ground | Limit | Margin |
|----------|--------------------|-------|--------|
| Rear overhang tip | ~2326mm | 2500mm | ~174mm |
| Point 1m from rear boundary | **~2434mm** | **2500mm** | **~66mm** |
| Front overhang tip (highest point) | **~2719mm** | 4000mm | ~1281mm |

See [01-planning-regulations.md](01-planning-regulations.md) for the calculation.

## Documentation Index

| Document | Contents |
|----------|----------|
| [01-planning-regulations.md](01-planning-regulations.md) | Scottish permitted development compliance |
| [02-foundations.md](02-foundations.md) | Foundation options, comparison, and recommendation |
| [03-structural-design.md](03-structural-design.md) | Frame, wall, roof, and cladding design |
| [04-materials-and-costings.md](04-materials-and-costings.md) | Full BOM with materialsmarket.com pricing |
| [05-build-guide.md](05-build-guide.md) | Step-by-step construction sequence |

## Dimensional Rationale

- **3200mm length**: Cut from 3.6m timber
- **1600mm width**: Two 1506mm joists come from each 3.6m length
- **Stud spacing**: 400mm centres divides evenly into both dimensions
- **Sheet joints**: Sheets are trimmed so that joints land on joists, studs or rafters
- **Centred door**: Leaves a 1210mm wide panel each side, one OSB sheet per side

## All Measurements

All dimensions are given in **mm** (millimetres) as primary units, with imperial
equivalents noted in parentheses where helpful. Conversions used:

- 1 inch = 25.4mm
- 1 foot = 304.8mm
- Timber sizes are given as finished/actual dimensions (e.g. 47x100mm, not nominal 4x2)

The chosen dimensions are kept in [design/parameters.toml](design/parameters.toml), and
`scripts/check_design.py` checks that these documents agree with it.
