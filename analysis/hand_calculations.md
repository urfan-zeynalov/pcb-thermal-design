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
- Modified Bessel functions read from textbook Table 17-4 (scaled values e⁻ˣI, eˣK, linear interpolation between rows, then unscaled). For A, m·r₂c = 10.51 is beyond the table, but the K₁(m·r₂c) terms are negligible there, so η ≈ C₂·K₁(mr₁)/K₀(mr₁) and the scaling cancels. For C and D, m·r₁ < 0.2 lies below the first row, so values are extrapolated linearly from the 0.2 and 0.4 rows (least accurate step).
- A_fin = 2π(r₂c² − r₁²) = 0.009797 m² (both faces), R_board = 1/(η · h_board · A_fin)

### Step 4: combine

1/R_total = 1/R_chip + 1/R_board, T_chip = 25 °C + 3 W × R_total

### Results

| Design | k in-plane (W/m·K) | m (1/m) | m·r₁ | m·r₂c | C₂ | η | R_board (K/W) | R_total (K/W) | T hand (°C) | T Fluent (°C) | Error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0.30 | 263.5 | 1.487 | 10.51 | 0.0275 | 0.036 | 171.3 | 80.40 | 266.2 | 285.4 | −6.7% |
| B | 9.07 | 47.93 | 0.270 | 1.912 | 0.151 | 0.350 | 17.5 | 15.7 | 72.0 | 116.3 | −38.1% |
| C | 17.83 | 34.19 | 0.193 | 1.364 | 0.212 | 0.471 | 13.0 | 12.0 | 61.0 | 98.0 | −37.8% |
| D | 35.36 | 24.28 | 0.137 | 0.968 | 0.298 | 0.537 | 11.4 | 10.6 | 56.8 | 84.9 | −33.1% |

Bessel values from Table 17-4:

| Design | I₀(mr₁) | I₁(mr₁) | K₀(mr₁) | K₁(mr₁) | I₁(mr₂c) | K₁(mr₂c) | Numerator | Denominator |
|---|---|---|---|---|---|---|---|---|
| A | – | – | eˣK₀ = 0.9632 | eˣK₁ = 1.2536 | beyond table | negligible | ratio 1.3015 | |
| B | 1.02391 | 0.13301 | 1.50508 | 3.75936 | 1.46384 | 0.15740 | 5.4822 | 2.3643 |
| C | 1.00840 | 0.09745 | 1.77931 | 4.88574 | 0.85212 | 0.33934 | 4.1302 | 1.8584 |
| D | 0.99508 | 0.07468 | 1.99819 | 5.79439 | 0.54190 | 0.63827 | 3.0923 | 1.7180 |

### Discussion

- The trend matches Fluent: more copper gives a higher fin efficiency (3.6% → 54%) and a cooler chip, with diminishing returns.
- The hand model always predicts a cooler chip. The error is small for bare FR-4, where heat stays within a few millimetres of the chip, and grows to −33% to −38% once copper spreads heat further (1/m ≈ 21 mm for B). The equal-area circle then overstates the usable board: the real board is a rectangle with only 25 mm to its side edges, the chip is off-centre (35 mm from the front edge, 45 mm from the back), and the board upstream of the chip pre-heats the air.

## Parts 2 and 3 (E–J)

In progress.
