# Fluent setup notes

ANSYS Fluent 2027 R1 (Student, limit about 1M cells). Case and data files are not stored here.

## Geometry (DesignModeler, half model)

| Part | Full size (mm) | Modelled (mm) |
|---|---|---|
| Duct | 250 × 50 × 100 | 250 × 50 × 50 |
| Board | 80 × 1.6 × 60 | 80 × 1.6 × 30 |
| Chip | 10 × 1 × 10 | 10 × 1 × 5 |

- Board starts 60 mm after the inlet, with 110 mm behind it; the chip is 35 mm from the board's leading edge
- Heat sinks: 10 × 10 × 1 mm base, 10 mm tall fins, about 312 mm³ of aluminum including the base
- Design H cones have a 0.1 mm tip radius, because sharp tips gave cells of near-zero quality
- Air, board, chip and heat sink are grouped into one part so that touching faces share mesh nodes

## Mesh

| Setting | Value |
|---|---|
| Global element size | 3 mm (3.5 mm for H) |
| Board / chip / heat sink size | 0.5 / 0.25 / 0.25 mm |
| Inflation on board and chip | 8 layers, first layer 0.05 mm, growth 1.2 |
| Growth rate | 1.2 (1.35 for H) |
| Elements | 783,479 (A–D), up to 1,012,872 (G, I, J) |
| Minimum orthogonal quality | 0.10 (A–D), 0.048–0.051 (E–J) |

See the [mesh independence study](../analysis/mesh_independence.md).

## Solver

- Pressure-based, steady, 3D double precision, laminar (Re ≈ 7,050 over the board), energy on, gravity off, no radiation
- Inlet: 1.5 m/s, 298.15 K. Outlet: 0 Pa gauge. Mid-plane: symmetry
- Chip heat generation: 3 × 10⁷ W/m³ (1.5 W in the half model)
- Solid–solid interfaces: coupled walls, no contact resistance

## Materials

| Material | Properties |
|---|---|
| Air (constant, at 40 °C) | ρ = 1.127 kg/m³, cp = 1007 J/kg·K, k = 0.02662 W/m·K, μ = 1.918 × 10⁻⁵ kg/m·s |
| Silicon | k = 148 W/m·K, ρ = 2330 kg/m³, cp = 712 J/kg·K |
| Aluminum | k = 237 W/m·K (Fluent's default of about 202 was changed) |
| Board | orthotropic, below |

| Design | k in-plane (W/m·K) | k through-plane (W/m·K) |
|---|---|---|
| A, E–H | 0.30 | 0.300 |
| B, J | 9.07 | 0.307 |
| C | 17.83 | 0.314 |
| D, I | 35.36 | 0.329 |

## Convergence

A run counts as converged when the maximum chip temperature is flat for at least 20 iterations, residuals are below the default criteria, and the energy balance closes to better than 0.1%. Runs took 107–155 iterations.
