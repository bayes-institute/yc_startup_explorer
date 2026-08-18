# Richelle et al. (2022) Digital Twin — Model-Based CHO Intensification | Invert

**URL:** https://invertbio.com/showcase/richelle-2022-digital-twin-cho
**Description:** A from-scratch implementation of the mechanistic CHO growth model from Richelle et al. (2022) as an executable digital twin — five kinetic parameters identified from fed-batch data, predicting culture dynamics from fed-batch through intensified perfusion.

---

## Richelle et al. (2022) Digital Twin — Model-Based CHO Intensification

A from-scratch implementation of the mechanistic CHO growth model from Richelle et al. (2022) as an executable digital twin — five kinetic parameters identified from fed-batch data, predicting culture dynamics from fed-batch through intensified perfusion.

### Reference

Richelle A, Corbett B, Agarwal P, Vernersson A, Trygg J, McCready C (2022). Model-based intensification of CHO cell cultures: One-step strategy from fed-batch to perfusion. Front. Bioeng. Biotechnol. 10:948905. doi: 10.3389/fbioe.2022.948905

### Summary

This report implements the complete mechanistic growth model from Richelle et al. (2022) as an executable digital twin. The model uses 5 kinetic parameters identified from fed-batch data to predict cell culture dynamics across three operating modes:

Fed-batch (Ambr® 250, 200 mL) — parameter identification

Intensified (Ambr® 250, 210 mL) — cross-validation with media exchange

Perfusion (2L Univessel®, 200 mL) — design with PI controller

The model's novelty is a catch-all "biomaterial" variable (
𝜙
𝑏
ϕ
b
	​

) that captures growth inhibition by accumulated by-products without requiring explicit metabolite tracking — enabling a single parameter set to predict behavior across all operating modes and scales.

### Model Structure

#### State Variables

Variable

	

Symbol

	

Unit

	

Description




Viable cells

	

𝑋
𝑣
X
v
	​




	

10
6
10
6
 cells/mL

	

Living cell population




Dead cells

	

𝑋
𝑑
X
d
	​




	

10
6
10
6
 cells/mL

	

Dead (intact) cells




Lysed cells

	

𝑋
𝑙
X
l
	​




	

10
6
10
6
 cells/mL

	

Lysed cell debris




Biomaterial

	

𝜙
𝑏
ϕ
b
	​




	

g/L

	

Catch-all inhibitory by-products




Volume

	

𝑉
V


	

L

	

Bioreactor working volume

#### Kinetic Parameters (Table 1 from paper)

Parameter

	

Value

	

Unit

	

Description




𝜇
𝑚
𝑎
𝑥
μ
max
	​




	

0.8384

	

1/day

	

Maximal growth rate




𝐾
𝐼
,
𝜙
𝑏
K
I,ϕ
b
	​

	​




	

24.3905

	

g/L

	

Biomaterial inhibition constant




𝑘
𝑑
k
d
	​




	

0.0209

	

1/day

	

Primary death rate




𝑘
𝑡
k
t
	​




	

0.0290

	

(
10
6
 cells/mL
)
−
1
⋅
day
−
1
(10
6
 cells/mL)
−1
⋅day
−1



	

Toxicity factor (lysed cells)




𝑘
𝑙
k
l
	​




	

0.7743

	

1/day

	

Lysing rate

Note on units: The paper's nomenclature lists rates as "1/h" but the dynamics (VCD peaking at day 7, doubling time ~20h) are only consistent with rates per day. 
𝜇
𝑚
𝑎
𝑥
=
0.8384
 h
−
1
μ
max
	​

=0.8384 h
−1
 would give a 50-minute doubling time — biologically impossible for CHO cells.

### ODE System — Core Simulation Engine

The following code block implements the complete Richelle et al. model (Eqs 8–14). All parameters are editable — change them and re-run to explore different cell lines or operating conditions.

Mass balances (Eqs 8–11):

𝑑
𝑋
𝑣
𝑑
𝑡
=
(
𝜇
𝑒
𝑓
𝑓
−
𝜇
𝑑
,
𝑒
𝑓
𝑓
−
𝐹
𝑓
𝑉
+
𝐹
ℎ
𝑉
)
𝑋
𝑣
dt
dX
v
	​

	​

=(μ
eff
	​

−μ
d,eff
	​

−
V
F
f
	​

	​

+
V
F
h
	​

	​

)X
v
	​

𝑑
𝑋
𝑑
𝑑
𝑡
=
𝜇
𝑑
,
𝑒
𝑓
𝑓
⋅
𝑋
𝑣
−
(
𝑘
𝑙
+
𝐹
𝑓
𝑉
−
𝐹
ℎ
𝑉
)
𝑋
𝑑
dt
dX
d
	​

	​

=μ
d,eff
	​

⋅X
v
	​

−(k
l
	​

+
V
F
f
	​

	​

−
V
F
h
	​

	​

)X
d
	​

𝑑
𝑋
𝑙
𝑑
𝑡
=
𝑘
𝑙
⋅
𝑋
𝑑
−
𝐹
𝑓
𝑉
⋅
𝑋
𝑙
dt
dX
l
	​

	​

=k
l
	​

⋅X
d
	​

−
V
F
f
	​

	​

⋅X
l
	​

𝑑
𝜙
𝑏
𝑑
𝑡
=
𝑋
𝑣
−
𝐹
𝑓
𝑉
⋅
𝜙
𝑏
dt
dϕ
b
	​

	​

=X
v
	​

−
V
F
f
	​

	​

⋅ϕ
b
	​

 .

### Fed-Batch Simulation (Experiments 1–4)

Reproduces Figure 2 and Supplementary Figure 2 from the paper: each experiment simulated with (a) the combined parameter set (blue solid), (b) experiment-specific parameters (green dashed), and (c) Monte Carlo uncertainty bands (
𝜃
±
2
𝜎
𝜃
θ±2σ
θ
	​

, 1000 samples). Red dots represent synthetic experimental data points.

Code · 216 lines
Fed-Batch Results (combined parameters):
  Peak VCD: 20.6 × 10⁶ cells/mL at day 6.9
  Final Viability: 64.9%
  Final Biomaterial: 135.1 g/L

Per-experiment parameter variation (Table 1):
  μ_max range: [0.8145, 0.8560]
  k_l range:   [0.6352, 0.8765] (largest variation)

### Intensified Culture Simulation (Experiments 5–7)

Media exchange (
𝐹
𝑓
=
𝐹
ℎ
F
f
	​

=F
h
	​

) removes lysed cells and biomaterial while retaining viable and dead cells, enabling sustained exponential growth.

Code · 64 lines
Intensified Results (P=1.25 vol/day):
  Peak VCD: 64.4 × 10⁶ cells/mL
  Biomaterial at day 10: 50.3 g/L
  Growth rate maintained: 0.091 /day (vs FB: 0.005 /day)

### Perfusion Simulation with PI Controller (Experiment 8)

Full perfusion design using parameters identified from fed-batch only. Includes:

Intensification phase (exponential growth to target)

PI-controlled bleed to maintain VCD setpoint

Process operation switches (Table 3 from paper)

Code · 130 lines
Perfusion Results:
  VCD at day 12: 50.0 (target: 50)
  VCD at day 20: 50.0 (target: 50)
  VCD at day 30: 70.0 (target: 70)
  Viability at day 25: 95.3%

### Productivity Comparison

Reproduces Table 4 from the paper — Volumetric Productivity (
𝑉
𝑃
VP) and Space-Time Yield (
𝑆
𝑇
𝑌
STY) across operating modes.

### Interactive Design Space Exploration

Use the dropdown menus below to select perfusion rate and VCD target. The simulation re-runs on each selection, showing VCD trajectory, biomaterial accumulation, viability, and growth rate — all interactive with hover, zoom, and pan.

Code · 207 lines
✓ Pre-computed 78 simulations (13 × 6)

✓ Interactive Plotly figure rendered
  • Drag the P slider to scrub through perfusion rates
  • All 6 VCD targets are overlaid, color-coded in the legend
  • Click a target in the legend to isolate/hide it
  • Hover any line to see the exact scenario and value

### Monte Carlo Parameter Uncertainty Analysis

Following Section 3.5 of the paper: 1000 normally distributed pseudo-random parameter sets sampled from 
𝜃
±
2
𝜎
𝜃
θ±2σ
θ
	​

 (using the Cramér-Rao bounds from Table 1). This propagates parameter identification uncertainty through the perfusion simulation to generate prediction confidence bands.

Code · 43 lines
Generated 1000 parameter sets

Parameter distributions (mean ± 2σ):
  mu_max  : 0.8384 ± 0.0010 (sampled range: [0.8353, 0.8415])
  K_I_ob  : 24.3905 ± 0.0452 (sampled range: [24.2425, 24.5519])
  k_d     : 0.0209 ± 0.0004 (sampled range: [0.0197, 0.0221])
  k_t     : 0.0290 ± 0.0004 (sampled range: [0.0279, 0.0304])
  k_l     : 0.7743 ± 0.1404 (sampled range: [0.3460, 1.3801])

Code · 86 lines
✓ Completed 1000 Monte Carlo simulations
  Time points per simulation: 420
  Total simulations: 1,000

Code · 101 lines
Steady-State VCD at Day 20 (target = 50 × 10⁶ cells/mL):
  Median: 45.72
  95% CI: [41.59, 48.81]
  IQR:    [43.98, 47.22]

Steady-State VCD at Day 30 (target = 70 × 10⁶ cells/mL):
  Median: 69.19
  95% CI: [67.51, 69.80]

Viability at Day 25 (after P reduction to 1.75 vol/day):
  Median: 95.9%
  95% CI: [95.4%, 96.3%]

Key insight: k_l (lysing rate) has the largest uncertainty (CV=9.06%)
  → Drives most of the viability prediction spread
  → VCD control is robust (PI controller compensates for parameter variation)

Code · 48 lines
Spearman correlations (parameter → VCD at day 20):
  μ_max   : - ρ=-0.015
  K_I,∅b  : + ρ=+0.012
  k_d     : - ρ=-0.006
  k_t     : +█ ρ=+0.048
  k_l     : +█ ρ=+0.040

Interpretation:
  • k_l dominates uncertainty — lysed cell dynamics are the least constrained
  • μ_max and K_I,∅b have tight CIs → growth prediction is robust
  • PI controller absorbs most parameter variation for VCD control
  • To reduce prediction uncertainty: measure lysed cells (LDH assay)

### Implementation Notes

#### What this demonstrates

Executable in-browser — no MATLAB license, no local installation, no IT overhead

Shareable — the report is a living document that any team member can re-run with different parameters

Extensible — add substrate kinetics, product quality models, or connect to real-time data

#### Model limitations (acknowledged in the paper)

No explicit substrate (glucose/glutamine) kinetics — uses catch-all biomaterial instead

Lysed cells (
𝑋
𝑙
X
l
	​

) are unobservable — acts as a degree of freedom

Viability prediction has larger residuals than VCD (strain-specific adaptation at day 11 not captured)

No product quality model (glycosylation, charge variants)

Assumes ideal cell retention filter (100% viable/dead cell retention)

#### Extensions possible in this framework

Add Monod substrate terms to 
𝜇
𝑒
𝑓
𝑓
μ
eff
	​

 (Eq 13 from paper)

Couple product titer with Luedeking-Piret kinetics

Add temperature/pH shift effects on growth rate

Implement MPC (Model Predictive Control) instead of PI for bleed

Monte Carlo parameter uncertainty (1000 samples as in paper's Figure 2)

#### Real-Time MVDA Batch Monitoring — Raw Material Lot Variability Detection

Multivariate statistical process control detecting an out-of-spec media lot in a 2000 L CHO fed-batch run — a 25-batch Normal Operating Condition reference flags raw-material lot-to-lot variability that passed CoA release.

#### PCA Reference Model — SiteB Tech Transfer Comparability

A PCA reference model trained on 84 primary-site runs, then used to project 15 SiteB tech-transfer runs and assess comparability — reference-only training that mirrors validating a model before new runs arrive.

#### Golden Batch Comparison: PD-GB vs Campaign Runs

A 1 L golden-batch reference (PD-GB) compared against a 13-run iPSC scale-up campaign from 1 L to 10 L — tracking differentiation-marker trajectories and each run's deviation from the golden profile.
