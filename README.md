# Cooling a Motor-Driver Chip Through Its PCB: How Many Copper Layers, and Which Fin Shape?

> 🚧 Work in progress: MENG3501 (Thermal-Fluid Sciences) final project, ADA University, Fall 2026. Fin study added at the request of the course instructor.

A 3 W motor-driver chip has no heat sink of its own. It sends its heat into the printed circuit board, which spreads it and loses it to an air stream on both faces. This project uses ANSYS Fluent to answer three questions, and checks every Fluent result against hand calculations:

1. **Copper layers:** what is the fewest 1 oz copper layers that keeps the chip below 85 °C, and why does adding more copper eventually stop helping?
2. **Fin shape:** for the same volume of fin material, which fin geometry removes the most heat, and why?
3. **Final:** is it better to add copper layers, fins, or both?

## Design cases

| Design | Change | Details |
|---|---|---|
| A | 0 copper layers | Bare FR-4 |
| B | 1 copper layer | Copper pour on the chip side |
| C | 2 copper layers | Pours on both faces |
| D | 4 copper layers | Two inner planes |
| E | Straight rectangular fins | 3 fins, 0.71 mm thick, on bare FR-4 |
| F | Straight triangular fins | 3 fins, 1.41 mm at the base, on bare FR-4 |
| G | Cylindrical pin fins | 9 pins, 1.73 mm diameter, on bare FR-4 |
| H | Conical pin fins | 9 cones, 3.0 mm base diameter, on bare FR-4 |
| I | Combined | Chosen copper board with the best fin |

Fins E–H sit on a 10 × 10 × 1 mm aluminium base on the chip, are 10 mm tall, and all use the same total fin volume (about 212 mm³).

## Method

- **Geometry:** 10 × 10 × 1 mm silicon chip (3 W) on an 80 × 60 × 1.6 mm board, in a 250 × 100 × 50 mm air duct; half model with a symmetry plane
- **CFD:** ANSYS Fluent, 3D, steady, laminar, conjugate heat transfer; air at 1.5 m/s and 25 °C
- **Copper layers:** not meshed (35 µm is too thin); smeared into an orthotropic board conductivity, with in-plane layers in parallel and through-plane layers in series
- **Hand calculations:** layer conductivities, laminar flat-plate h (with a separate h for the chip and fins, which start their own boundary layer), board and fin efficiency, chip-to-air thermal resistance, heat per unit fin volume, boundary-layer thickness

## Results

| Design | Max chip temperature | Status |
|---|---|---|
| A (0 layers) | 285.4 °C | Converged, energy balance error 0.0016% |
| B–I | – | In progress |

_Coming soon: chip temperature vs. copper layers, fin comparison, temperature contours, validation table._

## Repository layout

```
docs/       report, poster, problem statement
analysis/   hand calculations and plotting scripts, results table
figures/    images used in this README
fluent/     geometry and solver setup notes (case/data files not stored)
```

## Tools

ANSYS Student (Fluent, Meshing, DesignModeler/SpaceClaim), Python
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
