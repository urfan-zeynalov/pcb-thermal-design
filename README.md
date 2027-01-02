# Cooling a Motor-Driver Chip Through Its PCB: How Many Copper Layers, and Which Fin Shape?

> MENG3501 (Thermodynamics and Heat Transfer) final project, ADA University, Fall 2026. Simulations, analysis and documentation by Urfan Zeynalov. Simulations, hand calculations, report and poster are complete: [report](docs/MENG3501_G5_P13_Report.pdf) · [poster](docs/MENG3501_G5_P13_Poster.pdf).

**Result:** a bare board lets the chip reach 285 °C. Four copper layers plus a small pin-fin heat sink bring it down to 61 °C, and one copper layer plus the same heat sink gives 71 °C, against a limit of 85 °C.

![Maximum chip temperature of all ten designs](figures/max_chip_temperature.png)

A 3 W motor-driver chip has no heat sink of its own. It sends its heat into the printed circuit board, which spreads it and loses it to an air stream on both faces. This project uses ANSYS Fluent to answer three questions, and checks every Fluent result against hand calculations:

1. **Copper layers:** what is the fewest 1 oz copper layers that keeps the chip below 85 °C, and why does adding more copper eventually stop helping?
2. **Fin shape:** for the same volume of fin material, which fin geometry removes the most heat, and why?
3. **Final:** is it better to add copper layers, fins, or both, and what is the cheapest design that passes?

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
| H | Conical pin fins | 9 blunt cones, 2.9 mm base / 0.2 mm tip diameter, on bare FR-4 |
| I | Combined (best performance) | 4 copper layers + pin fins (G) |
| J | Combined (best cost) | 1 copper layer + pin fins (G) |

Fins E–H sit on a 10 × 10 × 1 mm aluminum base on the chip, are 10 mm tall, and all hold the same volume of aluminum (about 312 mm³).

## Method

- **Geometry:** 10 × 10 × 1 mm silicon chip (3 W) on an 80 × 60 × 1.6 mm board, in a 250 × 50 × 100 mm air duct (length × height × width); half model with a symmetry plane
- **CFD:** ANSYS Fluent, 3D, steady, laminar, conjugate heat transfer; air at 1.5 m/s and 25 °C
- **Copper layers:** not meshed (35 µm is too thin); smeared into an orthotropic board conductivity, with in-plane layers in parallel and through-plane layers in series
- **Hand calculations:** layer conductivities, laminar flat-plate h (with a separate h for the chip and fins, which start their own boundary layer), board and fin efficiency, chip-to-air thermal resistance

## Mesh

Tetrahedral air mesh with finer sizing on the board and chip and inflation layers on the solid surfaces. Each view is cut through the middle of the chip.

| Whole domain (Design D, 783,479 elements) | Close-up of the chip and board (Design D) |
| --- | --- |
| ![Design D mesh, whole domain](figures/mesh/design-d-iso.webp) | ![Design D mesh, close-up](figures/mesh/design-d-close.webp) |

| Design E, rectangular fins | Design F, triangular fins |
| --- | --- |
| ![Design E mesh](figures/mesh/design-e-close.webp) | ![Design F mesh](figures/mesh/design-f-close.webp) |

| Design G, cylindrical pins | Design H, conical pins |
| --- | --- |
| ![Design G mesh](figures/mesh/design-g-close.webp) | ![Design H mesh](figures/mesh/design-h-close.webp) |

Whole-domain and close-up views of all ten designs and the four mesh-study meshes: [`figures/mesh/`](figures/mesh/)

## Results

### Part 1: copper layers (complete)

| Design | Copper layers | Max chip temperature | Drop vs previous | 85 °C limit | Heat leaving through board |
|---|---|---|---|---|---|
| A | 0 | 285.4 °C | – | Fails | – |
| B | 1 | 116.3 °C | −169.1 °C | Fails (+31.3 °C) | 85% |
| C | 2 | 98.0 °C | −18.3 °C | Fails (+13.0 °C) | 88% |
| D | 4 | 84.9 °C | −13.1 °C | Meets by 0.09 °C | 90% |

| Design A | Design B |
| --- | --- |
| ![Design A](figures/design-a.webp) | ![Design B](figures/design-b.webp) |

| Design C | Design D |
| --- | --- |
| ![Design C](figures/design-c.webp) | ![Design D](figures/design-d.webp) |

All runs converged in 110 iterations on the same 783,479-cell mesh, with energy-balance errors of 0.0016–0.0033%.

**Findings so far**
- At least 4 copper layers are needed to keep the chip at or below 85 °C, and even then there is no safety margin.
- Strong diminishing returns: the first layer removes 169 °C, the next three together only 31 °C. Once the board spreads heat well, convection to the air becomes the limit.
- The hand (annular-fin) model gets less accurate as copper is added (error −6.7% for A, −33% to −38% for B–D), because the heat-spreading length grows towards the 25 mm distance from the chip to the board's side edges.
- Copper alone reaches the limit only just, which motivates the fin study (Part 2).

Temperatures in K; each panel has its own color scale, here and below.

### Part 2: fin shape (bare FR-4 board, equal aluminum volume)

| Design | Fin shape | Max chip temperature | 85 °C limit | Heat into heat sink |
|---|---|---|---|---|
| G | Cylindrical pins | **94.1 °C** | Fails (+9.1 °C) | 82% |
| E | Straight rectangular | 94.9 °C | Fails (+9.9 °C) | 82% |
| F | Straight triangular | 96.5 °C | Fails (+11.5 °C) | 82% |
| H | Conical pins | 111.3 °C | Fails (+26.3 °C) | 77% |

| Design G | Design E |
| --- | --- |
| ![Design G](figures/design-g.webp) | ![Design E](figures/design-e.webp) |

| Design F | Design H |
| --- | --- |
| ![Design F](figures/design-f.webp) | ![Design H](figures/design-h.webp) |

All four heat sinks hold the same aluminum volume (about 156 mm³ in the half model). Energy-balance errors are 0.001–0.03%.

**Findings so far**
- A 10 mm aluminum heat sink on a bare FR-4 board (E, 94.9 °C) beats a 2-layer copper board without fins (C, 98.0 °C). Fins take the heat straight from the chip into the air: 82% of it goes through the heat sink, so the poor board barely matters.
- Pin fins (G) come out best, but only 0.8 °C ahead of E, which is less than the mesh sensitivity below. Air flows around every side of each pin and the boundary layer restarts on each one.
- Tapered fins lose here. The contours show the short aluminum fins are almost uniformly hot, so tapering mainly removes surface (F). The wide cone bases also leave gaps of only about 0.4 mm, so the hottest part of each cone sits in nearly still air (H).
- No fin alone reaches 85 °C, which motivates the combined design.

Mesh note: Design H used a growth rate of 1.35 and a 3.5 mm global size to stay within the 1M-cell licence limit; all other designs used 1.2 and 3.0 mm.

### Part 3: combined designs (copper board + pin fins)

| Design | Configuration | Max chip temperature | Margin to 85 °C | Heat into heat sink / board |
|---|---|---|---|---|
| I (best performance) | 4 copper layers + pin fins | **61.1 °C** | 23.9 °C | 43% / 56% |
| J (best cost) | 1 copper layer + pin fins | **70.8 °C** | 14.2 °C | 54% / 44% |

| Design I | Design J |
| --- | --- |
| ![Design I](figures/design-i.webp) | ![Design J](figures/design-j.webp) |

**Findings**
- Copper alone (D) only just reaches the limit and fins alone (G) miss it. Together they give a real safety margin.
- The copper and the fins work through two separate heat paths, sideways through the board and up through the heat sink.
- The heat path follows the conductance. With 4 copper layers (I) the board carries most of the heat (56%); with 1 layer (J) the heat sink does (54%). Copper widens the board path; the fins add a second path beside it.
- Best engineering answer: a small aluminum pin-fin heat sink lets a cheap 1-layer board replace a 4-layer one and still keep a 14 °C margin. The extra three copper layers buy only about 10 °C more.

### Mesh independence

Design D was solved on four meshes. Details: [`analysis/mesh_independence.md`](analysis/mesh_independence.md)

| Mesh | Elements | Max chip temperature |
|---|---|---|
| Coarse | 270,258 | 93.1 °C |
| Medium | 423,871 | 93.2 °C |
| Baseline (used for A–J) | 783,479 | 84.9 °C |
| Fine | 1,039,935 | 81.4 °C |

| Coarse | Medium |
| --- | --- |
| ![Coarse mesh close-up](figures/mesh/mesh-study-coarse-close.webp) | ![Medium mesh close-up](figures/mesh/mesh-study-medium-close.webp) |

| Baseline | Fine |
| --- | --- |
| ![Baseline mesh close-up](figures/mesh/design-d-close.webp) | ![Fine mesh close-up](figures/mesh/mesh-study-fine-close.webp) |

The result is not fully mesh independent: refining from baseline to fine, the most the Student licence allows, still lowers the temperature by 3.5 °C. For Design D the baseline is on the safe side. Differences of only a few degrees between designs, such as E, F and G, should be read as tentative.

### Hand calculations (validation)

All ten designs are checked. Method and values: [`analysis/hand_calculations.md`](analysis/hand_calculations.md)

| Design | Hand calculation | Fluent | Error |
|---|---|---|---|
| A | 266.2 °C | 285.4 °C | −6.7% |
| B | 72.0 °C | 116.3 °C | −38.1% |
| C | 61.0 °C | 98.0 °C | −37.8% |
| D | 56.8 °C | 84.9 °C | −33.1% |
| E | 96.4 °C | 94.9 °C | +1.6% |
| F | 100.8 °C | 96.5 °C | +4.5% |
| G | 73.5 °C | 94.1 °C | −21.9% |
| H | 78.9 °C | 111.3 °C | −29.1% |
| I | 45.9 °C | 61.1 °C | −24.9% |
| J | 51.5 °C | 70.8 °C | −27.3% |

The hand calculations get every trend right. They are within 7% where the textbook geometry matches the real shape (A, E, F). The board model (a circular fin) overstates how far copper can spread heat on the real rectangular board (B–D), and the pin-fin model (isolated cylinders) misses the air bypassing the dense pin array (G, H); I and J inherit both.

Full numbers: [`analysis/results.csv`](analysis/results.csv)

## Limitations

- Copper planes are modelled as an equivalent board conductivity, so traces, vias and gaps are ignored
- No contact resistance between chip, board and heat sink; no radiation; constant air properties
- One airflow only (1.5 m/s), and no physical test yet

## Repository layout

```
docs/       final report and A1 poster (PDF)
analysis/   results tables, hand calculations, mesh study, plotting script
figures/    temperature contours, mesh views, charts and convergence plots
fluent/     geometry, mesh and solver setup notes (case/data files not stored)
```

Redraw the two charts from the CSV files with `python analysis/plot_results.py` (needs matplotlib).

## Tools

ANSYS Student 2027 R1 (DesignModeler, Meshing, Fluent), Python, hand calculations
