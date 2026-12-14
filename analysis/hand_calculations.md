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

## Part 2: fin geometries (E–H)

With a heat sink on the chip, the chip loses heat through three parallel paths: up into the aluminium heat sink, down into the bare FR-4 board, and out of its four side faces (the top is covered by the heat-sink base).

### Assumptions

As in Part 1, plus: the heat-sink base is at the chip temperature; one average h on each fin; each pin is treated as an isolated cylinder in the free stream; the conical pins are treated as sharp cones (the real tip is 0.2 mm blunt).

### Paths shared by all fin designs

- Board: bare FR-4, the same as Design A: R_board = 171.3 K/W
- Chip sides: A_sides = 4 × (10 × 1 mm) = 4.0×10⁻⁵ m², R_sides = 1/(47.15 × 4.0×10⁻⁵) = 530.2 K/W
- Heat-sink base: top 1.0×10⁻⁴ m² minus the fin footprints, plus four sides 4.0×10⁻⁵ m²

### Method

- ε = η·A_fin/A_b
- R_hs = 1/(h_base·A_unfin + η·h_fin·A_fin), h_base = 47.15 W/m²·K
- 1/R_total = 1/R_hs + 1/R_board + 1/R_sides, T_chip = 25 °C + 3 W × R_total
- Plate fins (E, F), 10 mm long in the flow: h = 47.15 W/m²·K
- Pins (G, H): Churchill–Bernstein (Section 19-4), Nu = 0.3 + 0.62 Re^½ Pr^⅓ / [1 + (0.4/Pr)^⅔]^¼ · [1 + (Re/282,000)^⅝]^⅘
- Fin efficiency (Table 17-3, aluminium k = 237 W/m·K, L = 10 mm):
  - Rectangular: m = √(2h/kt), L_c = L + t/2, η = tanh(mL_c)/(mL_c)
  - Triangular: m = √(2h/kt), η = (1/mL)·I₁(2mL)/I₀(2mL)
  - Pin: m = √(4h/kD), L_c = L + D/4, η = tanh(mL_c)/(mL_c)
  - Conical pin: m = √(4h/kD), η = (2/mL)·I₂(2mL)/I₁(2mL), I₂(x) = I₀(x) − (2/x)·I₁(x)

### Design E (3 rectangular fins, t = 0.71 mm)

- h = 47.15 W/m²·K
- m = √(2 × 47.15 / (237 × 0.00071)) = 23.67 m⁻¹, L_c = 0.01035 m, m·L_c = 0.245
- tanh(0.245) = 0.2402, η = 0.980
- A_fin = 3 × 2 × 0.01 × 0.01035 = 6.21×10⁻⁴ m², A_b = 2.13×10⁻⁵ m², A_unfin = 1.187×10⁻⁴ m²
- ε = 28.6
- R_hs = 1/(0.005597 + 0.028695) = 29.16 K/W
- 1/R_total = 0.034294 + 0.005838 + 0.001886 = 0.042018, R_total = 23.80 K/W
- T_chip = 96.4 °C (Fluent 94.9 °C, error +1.6%)
- Heat split: heat sink 82%, board 14%, chip sides 4% (Fluent 82/15/3)

### Design F (3 triangular fins, base t = 1.41 mm)

- h = 47.15 W/m²·K
- m = 16.80 m⁻¹, m·L = 0.1680, x = 2mL = 0.3360
- Table 17-4, rows 0.2 and 0.4, f = 0.6799: e⁻ˣI₀ = 0.7389, I₀ = 0.7389 × e^0.336 = 1.0339; e⁻ˣI₁ = 0.1194, I₁ = 0.1670
- η = 0.1670 / (0.1680 × 1.0339) = 0.962
- Slant length 0.010025 m, A_fin = 6.015×10⁻⁴ m², A_b = 4.23×10⁻⁵ m², A_unfin = 9.77×10⁻⁵ m²
- ε = 13.7
- R_hs = 1/(0.004607 + 0.027271) = 31.37 K/W
- 1/R_total = 0.031878 + 0.005838 + 0.001886 = 0.039602, R_total = 25.25 K/W
- T_chip = 100.8 °C (Fluent 96.5 °C, error +4.5%)

### Design G (9 cylindrical pins, D = 1.73 mm)

- Re = 152.5, Nu = 6.394, h = 98.38 W/m²·K
- m = 30.98 m⁻¹, L_c = 0.010433 m, m·L_c = 0.3232
- tanh(0.3232) = 0.3124, η = 0.967
- A_fin = 9π × 0.00173 × 0.010433 = 5.103×10⁻⁴ m², A_b = 2.116×10⁻⁵ m², A_unfin = 1.188×10⁻⁴ m²
- ε = 23.3
- R_hs = 1/(0.005604 + 0.048526) = 18.47 K/W
- 1/R_total = 0.054142 + 0.005838 + 0.001886 = 0.061866, R_total = 16.17 K/W
- T_chip = 73.5 °C (Fluent 94.1 °C, error −21.9%)

### Design H (9 conical pins, base D = 2.895 mm)

- h at the mean diameter 1.4475 mm: Re = 127.6, Nu = 5.870, h = 107.95 W/m²·K
- m = 25.09 m⁻¹, m·L = 0.2509, x = 2mL = 0.5017
- I₂ = I₀ − (2/x)·I₁ subtracts two nearly equal numbers, so the ~1% interpolation error of Table 17-4 gives η > 1. The power series is used instead (exact to four digits for small x). q = (x/2)² = 0.062931:
  - I₁ = (x/2)(1 + q/2 + q²/12) = 0.25884
  - I₂ = (q/2)(1 + q/3 + q²/24) = 0.032131
- η = 2 × 0.032131 / (0.25086 × 0.25884) = 0.990
- Slant height 0.010104 m, A_fin = 4.135×10⁻⁴ m², A_b = 5.924×10⁻⁵ m², A_unfin = 8.076×10⁻⁵ m²
- ε = 6.9
- R_hs = 1/(0.003808 + 0.044178) = 20.84 K/W
- 1/R_total = 0.047985 + 0.005838 + 0.001886 = 0.055709, R_total = 17.95 K/W
- T_chip = 78.9 °C (Fluent 111.3 °C, error −29.1%)

### Summary of Part 2

| Design | Fin shape | h (W/m²·K) | η | ε | A_fin (m²) | R_hs (K/W) | R_total (K/W) | T hand (°C) | T Fluent (°C) | Error |
|---|---|---|---|---|---|---|---|---|---|---|
| E | Rectangular | 47.15 | 0.980 | 28.6 | 6.21×10⁻⁴ | 29.16 | 23.80 | 96.4 | 94.9 | +1.6% |
| F | Triangular | 47.15 | 0.962 | 13.7 | 6.015×10⁻⁴ | 31.37 | 25.25 | 100.8 | 96.5 | +4.5% |
| G | Cylindrical pins | 98.38 | 0.967 | 23.3 | 5.103×10⁻⁴ | 18.47 | 16.17 | 73.5 | 94.1 | −21.9% |
| H | Conical pins | 107.95 | 0.990 | 6.9 | 4.135×10⁻⁴ | 20.84 | 17.95 | 78.9 | 111.3 | −29.1% |

## Part 3: combined designs (I, J)

Same three parallel paths, with the pin-fin heat sink of G and the copper board of D (I) or B (J).

| Design | R_hs (K/W) | R_board (K/W) | R_sides (K/W) | R_total (K/W) | T hand (°C) | T Fluent (°C) | Error | Heat split board / heat sink / sides (hand) | Fluent |
|---|---|---|---|---|---|---|---|---|---|
| I | 18.47 | 11.41 | 530.2 | 6.961 | 45.9 | 61.1 | −24.9% | 61 / 38 / 1% | 56 / 43 / 2% |
| J | 18.47 | 17.49 | 530.2 | 8.834 | 51.5 | 70.8 | −27.3% | 51 / 48 / 2% | 44 / 54 / 2% |

## Discussion (E–J)

- Plate fins (E, F) are within 5% of Fluent: flat-plate h and fin theory describe them well, and with a heat sink most heat bypasses the board, so the board-shape error of B–D barely matters.
- Pin fins (G, H) come out 22–29% too cool. Churchill–Bernstein assumes an isolated cylinder in undisturbed air, but in the 3 × 3 array the gaps are narrow (1.6 mm for G, 0.43 mm at the cone bases for H), so air bypasses the block and the back rows sit in the wake of the front rows.
- I and J inherit the errors of both the copper-board and pin-fin models, but the hand method reproduces every trend and the heat split.
- Overall, the hand calculations are accurate (within 7%) where the textbook geometry matches the real shape (A, E, F) and less accurate where it does not.
