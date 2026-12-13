# Hand calculations

Validation of the Fluent results with textbook relations from Çengel, Cimbala & Ghajar, *Fundamentals of Thermal-Fluid Sciences*, 6th ed. (2022).

## Part 1: copper layers (A–D)

The chip loses heat through two parallel paths: from its own exposed surfaces straight into the air, and down into the board, which acts as a fin.

### Step 1: convection coefficients (Section 19-3)

Air at 40 °C: ρ = 1.127 kg/m³, cp = 1007 J/kg·K, k = 0.02662 W/m·K, μ = 1.918×10⁻⁵ kg/m·s, V = 1.5 m/s.

Laminar flat plate: Re = ρVL/μ, Nu = 0.664 Re^0.5 Pr^(1/3), h = Nu·k/L. Pr = 0.7256.

| Surface | L (m) | Re | Nu | h (W/m²·K) |
|---|---|---|---|---|
| Board | 0.08 | 7,051 | 50.10 | 16.67 |
| Chip | 0.01 | 881 | 17.71 | 47.15 |

The chip stands 1 mm above the board, so a new thin boundary layer starts at its front edge; it uses its own 10 mm length.

### Step 2: chip surface path

A_chip = 10×10 mm top + 4 × (10×1 mm) sides = 1.4×10⁻⁴ m²

R_chip = 1/(h_chip · A_chip) = 151.5 K/W

### Step 3: board as an annular fin (Section 17-6, Table 17-3)

There is no textbook formula for a rectangular board with a square heat source, so the chip and board are replaced by circles of equal area:

- r₁ = √(100/π) mm = 5.642 mm
- r₂ = √(4800/π) mm = 39.088 mm, r₂c = r₂ + t/2 = 39.888 mm (t = 1.6 mm)
- m = √(2·h_board/(k·t)), with k the in-plane board conductivity
- η = C₂ · [K₁(mr₁)I₁(mr₂c) − I₁(mr₁)K₁(mr₂c)] / [I₀(mr₁)K₁(mr₂c) + K₀(mr₁)I₁(mr₂c)], C₂ = (2r₁/m)/(r₂c² − r₁²)
- Modified Bessel functions evaluated with Excel BESSELI / BESSELK
- A_fin = 2π(r₂c² − r₁²) = 0.009797 m² (both faces), R_board = 1/(η · h_board · A_fin)

### Step 4: combine

1/R_total = 1/R_chip + 1/R_board, T_chip = 25 °C + 3 W × R_total

### Results

| Design | k in-plane (W/m·K) | m (1/m) | m·r₁ | m·r₂c | C₂ | η | R_board (K/W) | R_total (K/W) | T hand (°C) | T Fluent (°C) | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0.30 | 263.5 | 1.487 | 10.51 | 0.0275 | 0.036 | 171.6 | 80.46 | 266.4 | 285.4 | −6.7% |
| B | 9.07 | 47.93 | 0.270 | 1.912 | 0.151 | 0.327 | 18.7 | 16.7 | 75.0 | 116.3 | −35.5% |
| C | 17.83 | 34.19 | 0.193 | 1.364 | 0.212 | 0.477 | 12.8 | 11.8 | 60.5 | 98.0 | −38.3% |
| D | 35.36 | 24.28 | 0.137 | 0.968 | 0.298 | 0.637 | 9.6 | 9.0 | 52.1 | 84.9 | −38.6% |

### Discussion

- For A, m·r₂c ≈ 10.5, so the K₁(m·r₂c) terms vanish and η ≈ C₂·K₁(mr₁)/K₀(mr₁).
- The trend matches Fluent: more copper gives a higher fin efficiency (3.6% → 64%) and a cooler chip, with diminishing returns.
- The hand model always predicts a cooler chip. The error is small for bare FR-4, where heat stays within a few millimetres of the chip, and grows to about −38% once copper spreads heat further (1/m ≈ 21 mm for B). The equal-area circle then overstates the usable board: the real board is a rectangle with only 25 mm to its side edges, the chip is off-centre (35 mm from the front edge, 45 mm from the back), and the board upstream of the chip pre-heats the air.

## Parts 2 and 3 (E–J)

In progress.
