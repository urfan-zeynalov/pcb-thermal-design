# Mesh independence study

Design D (4 copper layers) was solved on four meshes. Only the global, board and chip element sizes changed; inflation layers, solver setup and convergence criteria stayed the same.

Design D was chosen because it sits right at the 85 °C limit, and because the fin designs (E–J) already use close to the 1M-cell Student limit and could not be refined.

| Mesh | Global / board / chip size (mm) | Elements | Min orthogonal quality | Max chip temperature | Change vs baseline |
|---|---|---|---|---|---|
| Coarse | 5.0 / 0.90 / 0.45 | 270,258 | 0.109 | 93.1 °C | +9.7% |
| Medium | 4.0 / 0.70 / 0.35 | 423,871 | 0.137 | 93.2 °C | +9.8% |
| Baseline (used for A–J) | 3.0 / 0.50 / 0.25 | 783,479 | 0.10 | 84.9 °C | – |
| Fine | 2.7 / 0.42 / 0.21 | 1,039,935 | 0.067 | 81.4 °C | −4.1% |

![Chip temperature against mesh size](../figures/mesh_independence.png)

## What it shows

- The result is **not fully mesh independent**. From baseline to fine the chip temperature still falls by 3.5 °C, and the licence limit prevents a finer check.
- For Design D the baseline is on the safe side: it predicts a hotter chip than the fine mesh. On the fine mesh D has a margin of about 3.6 °C instead of 0.1 °C.
- The other designs were not refined. They use similar mesh settings, so a similar bias is expected, but that is an assumption.
- Differences of a few degrees between designs are within this mesh sensitivity. The order of E, F and G (94.1–96.5 °C) is therefore tentative. The large differences (bare board vs copper, cones vs other fins, combined vs single) are not affected.

![Design D contours on the four meshes](../figures/mesh_study_contours.png)

Temperatures in K; each panel has its own color scale. Monitor and residual plots: [`figures/convergence/`](../figures/convergence/)
