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

### Part 1: copper layers (complete)

| Design | Copper layers | Max chip temperature | Drop vs previous | 85 °C limit | Heat leaving through board |
|---|---|---|---|---|---|
| A | 0 | 285.4 °C | – | Fails | – |
| B | 1 | 116.3 °C | −169.1 °C | Fails (+31.3 °C) | 85% |
| C | 2 | 98.0 °C | −18.3 °C | Fails (+13.0 °C) | 88% |
| D | 4 | 84.9 °C | −13.1 °C | Meets by 0.09 °C | 90% |

All runs converged in 110 iterations on the same 783,479-cell mesh, with energy-balance errors of 0.0016–0.0033%.

**Findings so far**
- At least 4 copper layers are needed to keep the chip at or below 85 °C, and even then there is no safety margin.
- Strong diminishing returns: the first layer removes 169 °C, the next three together only 31 °C. Once the board spreads heat well, convection to the air becomes the limit.
- The hand (annular-fin) model gets less accurate as copper is added (CFD/hand temperature-rise ratio 1.22 → 2.24), because the heat-spreading length grows past the 25 mm distance from the chip to the board's side edges.
- Copper alone reaches the limit only just, which motivates the fin study (Part 2).

### Part 2: fins and combined design

| Design | Max chip temperature | Status |
|---|---|---|
| E–I | – | In progress |

Full numbers: [`analysis/results.csv`](analysis/results.csv)

## Repository layout

```
docs/       report, poster, problem statement
analysis/   hand calculations and plotting scripts, results table
figures/    images used in this README
fluent/     geometry and solver setup notes (case/data files not stored)
```

## Tools

ANSYS Student (Fluent, Meshing, DesignModeler/SpaceClaim), Python
