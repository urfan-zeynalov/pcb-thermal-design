# Cooling a Motor-Driver Chip Through Its PCB: How Many Copper Layers?

> 🚧 Work in progress: MENG3501 (Thermal-Fluid Sciences) final project, ADA University, Fall 2026.

A 3 W motor-driver chip has no heat sink. It sends its heat into the printed circuit board, which spreads it and loses it to an air stream on both faces. This project uses ANSYS Fluent to find **the fewest 1 oz copper layers that keep the chip below 85 °C**, and explains **why adding more copper eventually stops helping**. Every Fluent result is checked against hand calculations.

## Design cases

| Design | Copper layers | Board |
|---|---|---|
| A | 0 | Bare FR-4 |
| B | 1 | Copper pour on the chip side |
| C | 2 | Pours on both faces |
| D | 4 | Four-layer board with two inner planes |

## Method

- **Geometry:** 10 × 10 × 1 mm silicon chip (3 W) on an 80 × 60 × 1.6 mm board, in a 250 × 100 × 50 mm air duct
- **CFD:** ANSYS Fluent, 3D, steady, laminar, conjugate heat transfer; the board is modelled as one solid with orthotropic (direction-dependent) thermal conductivity
- **Hand calculations:** layer conductivities (parallel and series), laminar flat-plate h, board treated as an annular fin, chip-to-air thermal resistance, boundary-layer thickness

## Results

_Coming soon: chip temperature vs. copper layers, temperature contours, validation table._

## Repository layout

```
docs/       report, poster, problem statement
analysis/   hand calculations and plotting scripts, results table
figures/    images used in this README
fluent/     geometry and solver setup notes (case/data files not stored)
```

## Tools

ANSYS Student (Fluent, Meshing, DesignModeler/SpaceClaim), Python
