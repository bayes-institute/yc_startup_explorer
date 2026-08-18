# Real-Time MVDA Batch Monitoring — Raw Material Lot Variability Detection | Invert

**URL:** https://invertbio.com/showcase/real-time-mvda-batch-monitoring
**Description:** Multivariate statistical process control detecting an out-of-spec media lot in a 2000 L CHO fed-batch run — a 25-batch Normal Operating Condition reference flags raw-material lot-to-lot variability that passed CoA release.

---

## Real-Time MVDA Batch Monitoring — Raw Material Lot Variability Detection

Multivariate statistical process control detecting an out-of-spec media lot in a 2000 L CHO fed-batch run — a 25-batch Normal Operating Condition reference flags raw-material lot-to-lot variability that passed CoA release.

### Scenario

Raw material lot-to-lot variability is the dominant unsolved monitoring problem in biopharmaceutical manufacturing. Every operator has experienced a batch that underperforms on a media lot that passed all Certificate of Analysis (CoA) release specifications. A 2000L CHO fed-batch batch represents $500K–2M in materials and opportunity cost.

This report demonstrates how multivariate statistical process control (MSPC) detects an out-of-spec media lot in a 2000L CHO fed-batch fermentation. The scenario:

25 recent batches form the Normal Operating Condition (NOC) reference set ("golden batches"), all run on media lot A

Run-026 starts on a new media lot B

The CoA is within all release specifications: total amino acid concentration passes, individual amino acid quantitations all pass

Three specific amino acids (asparagine, glutamine, cysteine) are at the low end of their tolerance ranges — each individually within ±5% of nominal

The joint effect causes earlier-than-normal amino acid limitation in the bioreactor starting around hour 100

The cells respond predictably: amino acid limitation shifts metabolism toward higher lactate production. Lactate accumulation acidifies the medium, the controller increases base addition to hold pH, CO₂ stripping behavior changes, and glucose uptake rate increases as cells compensate metabolically. None of these shifts crosses a univariate alarm threshold. Temperature, pH, DO, agitation, and all directly-measured CoA-controlled inputs read correctly throughout — no instrument failure, no PID malfunction, no operator error.

Only the multivariate correlation structure reveals the problem. The MVDA model's SPE statistic detects the anomaly within 39 hours of metabolic onset — days before the offline metabolite panel would reliably flag the lactate excursion.

### Synthetic Data Generation

The dataset consists of 26 batches of a 2000L CHO fed-batch process:

Duration: 14 days (336 hours)

Sampling: hourly (337 timepoints per batch)

11 process variables: Temperature (°C), pH, DO (%), Agitation (rpm), Air Sparge (L/min), O₂ Sparge (L/min), CO₂ Sparge (L/min), Base Addition (mL/h), Feed Rate (mL/h), VCD (×10⁶ cells/mL), Viability (%)

25 golden batches generated from a latent factor model (3 factors: growth rate, metabolic efficiency, feed timing) with realistic batch-to-batch variability

Run-026 generated near the golden batch mean, then perturbed with a metabolic shift fault starting at hour 100

The fault mechanism implements a sigmoid ramp: metabolic_shift(t) = 1 / (1 + exp(-(t - 130) / 8)) for t ≥ 100, reaching full effect (~1.0) by hour 160. The shift adds sigma-scaled offsets to 7 variables (Base Addition, CO₂ Sparge, O₂ Sparge, Feed Rate, DO, Agitation, Viability) that break the normal correlation structure between these variables and VCD — mimicking the downstream effects of amino acid limitation driving altered cellular metabolism without a corresponding change in cell density.

The mechanism by which a passing-CoA media lot still shifts process behavior: each of the three amino acids (asparagine, glutamine, cysteine) is individually within ±5% of nominal, but their joint depletion triggers earlier amino acid limitation → metabolic shift → elevated lactate → cascading effects on base demand, CO₂ equilibrium, glucose consumption, and oxygen uptake.

#### Univariate Verification

All 11 variables remain within ±2σ of the golden batch envelope at every timepoint throughout the 14-day batch. Maximum observed |z-score| = 1.80 (DO at hour 249). This confirms that no univariate SPC chart would trigger an alarm — the fault is invisible to traditional monitoring.

Code · 23 lines
| Variable      |   h100 |   h150 |   h200 |   h250 |   h300 |   Max |z| |
|:--------------|-------:|-------:|-------:|-------:|-------:|----------:|
| Temperature   |  -0.62 |   0.78 |   0.19 |   0.47 |  -0.18 |      0.78 |
| pH            |   0.23 |   0.17 |   0.5  |  -0.06 |   0.07 |      0.5  |
| DO            |  -0.15 |  -1.26 |  -1.19 |  -0.96 |  -1.34 |      1.34 |
| Agitation     |   0.37 |   1.62 |   1.71 |   1.72 |   1.72 |      1.75 |
| Air Sparge    |   0.17 |  -0.01 |   0.07 |  -0.11 |  -0.15 |      0.17 |
| O2 Sparge     |   0.41 |   1.67 |   1.73 |   1.63 |   1.61 |      1.76 |
| CO2 Sparge    |  -0.46 |   1.17 |   1.53 |   1.43 |   1.51 |      1.56 |
| Base Addition |  -0.06 |   1.52 |   1.73 |   1.7  |   1.73 |      1.76 |
| Feed Rate     |  -0.31 |   1.51 |   1.65 |   1.66 |   1.66 |      1.7  |
| VCD           |  -0.42 |  -0.43 |  -0.44 |  -0.45 |  -0.45 |      0.47 |
| Viability     |   0.31 |  -1.45 |  -1.49 |  -1.59 |  -1.48 |      1.72 |

**All variables remain within ±2σ (max |z| = 1.80). Univariate SPC: 0 alarms.**

### Time-Slice PCA Model with Dynamic Limits

The monitoring model uses a time-slice PCA approach (Nomikos & MacGregor, 1995): at each hourly timepoint, a local PCA model with 3 principal components is fitted on the 25×11 golden batch cross-section. This captures the normal correlation structure at each process phase.

3 principal components (explaining 85–90% of variance depending on process phase)

Standardization: mean-centering and unit-variance scaling at each timepoint

T² limit: F-distribution parametric limit = 9.98 (F(3, 22, 0.95) = 3.049, scaled by p(n-1)/(n-p))

SPE limit: empirical 95th percentile of golden batch SPE at each timepoint, smoothed with a 9-point moving average

Alarm rule: 4 consecutive hourly points above the 95% limit (reduces nuisance alarms from transient excursions)

The dynamic SPE limit naturally adapts to process phase — higher during lag phase (less structured data), lower during exponential growth (tight correlation structure), and moderately higher during stationary phase (more biological variability).

### Hotelling's T² Trajectory

T² remains well below the 95% F-distribution limit throughout the entire batch. The maximum T² for Run-026 is 6.82 versus a limit of 9.98. This is expected: the metabolic shift creates a NEW correlation pattern (Base/CO₂/Feed shifting without corresponding VCD change) rather than an extreme version of the normal variation captured by the model's principal components. T² only detects faults that move along the directions already captured by the model.

### SPE Trajectory with Alarm

### Combined Monitoring Dashboard

The combined dashboard is the operator's primary monitoring view. The upper panel (T²) confirms no extreme variation along known process directions. The lower panel (SPE) shows the rising residual pattern beginning around hour 120, with the alarm triggering at hour 139 after 4 consecutive points exceed the dynamic 95% limit. Phase shading (Lag → Exponential → Stationary/Production) provides process context.

### Contribution Analysis at Alarm

The contribution analysis at the alarm timepoint reveals the metabolic stress fingerprint:

Viability (12.2× golden p95): early decline from amino acid limitation stress — cells are metabolically compromised before density drops

Agitation (13.4× golden p95): DO cascade compensation for elevated oxygen uptake rate — the control system is working harder to maintain DO setpoint

Feed Rate (2.4× golden p95): accelerated glucose consumption as cells shift to less efficient glycolytic metabolism

VCD (2.2× golden p95): subtle divergence from expected growth trajectory

The pattern is consistent with amino acid limitation driving a metabolic shift: cells compensate for limiting amino acids by increasing glycolytic flux, producing more lactate, consuming more oxygen, and experiencing early viability decline. Base Addition and CO₂ Sparge shifts are partially absorbed by the PCA model (they normally correlate with cell density on PC1/PC2), but their contribution to the overall SPE signal is captured through the downstream effects on agitation and viability.

### Univariate Counterfactual

Traditional univariate SPC would generate zero alarms for Run-026. Every single variable remains within its ±2σ control band throughout the entire 14-day batch. An operator monitoring individual Shewhart charts, CUSUM charts, or EWMA charts would see nothing abnormal. The fault is invisible to any single-variable monitoring approach because no single variable is "out of spec" — only the joint correlation pattern between variables has changed.

### PCA Score Trajectory

The score trajectory shows Run-026 drifting from the center of the golden batch cluster toward the T² ellipse boundary over the 30 hours preceding the alarm. The trajectory moves in the direction of increasing Base Addition, CO₂ Sparge, and Feed Rate scores (upper-right quadrant), consistent with the metabolic shift pulling the process away from its normal operating region. Note that the T² ellipse is not breached — the fault creates residual variance (SPE) rather than extreme scores.

### Operational Decision Tree

When the SPE alarm fires at hour 139, the operator follows this decision protocol:

Confirm alarm is not a transient excursion (4 consecutive points already verified by alarm logic)

Pull an immediate manual offline metabolite panel: lactate, glucose, amino acid spot check (asparagine, glutamine, cysteine)

Review contribution analysis: identify which variables are driving the SPE signal

Compare new media lot CoA against golden batch lot CoAs — specifically check the amino acids at the lower end of their specification ranges

Decision gate:

If lactate is elevated AND amino acids are depleted → confirm media lot variability

Assess whether supplemental amino acid feed can rescue the batch

If not rescuable → hold for QA review, document deviation per CAPA process

If rescuable → implement corrective amino acid bolus, continue monitoring

Document: deviation report, lot comparison, MVDA alarm record, disposition decision

The operator is alerted with 8.2 days of remaining batch time — sufficient to implement corrective action (amino acid supplementation) or make an informed hold/continue decision before the batch reaches a point of no return.

### Detection Performance Summary

Code · 23 lines
| Metric                                 | Value                                        |
|:---------------------------------------|:---------------------------------------------|
| Metabolic shift onset                  | Hour 100 (Day 4.2)                           |
| SPE alarm fires                        | Hour 139 (Day 5.8)                           |
| Detection delay from onset             | 39 hours (1.6 days)                          |
| T² alarm                               | Does not trigger (fault orthogonal to model) |
| False alarm rate (golden batches)      | 1/25 (4%)                                    |
| Max T² (Run-026)                       | 6.82 (limit: 9.98)                           |
| Max SPE (Run-026)                      | 7.40 (limit at that hour: 4.28)              |
| Time saved vs offline metabolite panel | 53 hours (2.2 days)                          |
| Remaining batch time at alarm          | 197 hours (8.2 days)                         |
| Univariate alarms triggered            | 0 / 11 variables                             |
| Model components                       | 3 PCs (87.7% variance explained)             |
| NOC reference set                      | 25 golden batches                            |
| Process variables monitored            | 11                                           |
| Batch value at risk                    | $500K–2M (materials + opportunity cost)      |

Detected within 39 hours of metabolic onset. Alarmed 2.2 days before the scheduled offline metabolite panel would have reliably caught the lactate excursion. Operator alerted with 8.2 days of remaining batch time to intervene.

### References

Nomikos, P. & MacGregor, J.F. (1995). "Multivariate SPC Charts for Monitoring Batch Processes." Technometrics, 37(1), 41-59.

Jackson, J.E. & Mudholkar, G.S. (1979). "Control Procedures for Residuals Associated with Principal Component Analysis." Technometrics, 21(3), 341-349.

Wise, B.M. & Gallagher, N.B. (1996). "The process chemometrics approach to process monitoring and fault detection." Journal of Process Control, 6(6), 329-348.

Kourti, T. & MacGregor, J.F. (1995). "Process analysis, monitoring and diagnosis, using multivariate projection methods." Chemometrics and Intelligent Laboratory Systems, 28(1), 3-21.

#### Richelle et al. (2022) Digital Twin — Model-Based CHO Intensification

A from-scratch implementation of the mechanistic CHO growth model from Richelle et al. (2022) as an executable digital twin — five kinetic parameters identified from fed-batch data, predicting culture dynamics from fed-batch through intensified perfusion.

#### PCA Reference Model — SiteB Tech Transfer Comparability

A PCA reference model trained on 84 primary-site runs, then used to project 15 SiteB tech-transfer runs and assess comparability — reference-only training that mirrors validating a model before new runs arrive.

#### Golden Batch Comparison: PD-GB vs Campaign Runs

A 1 L golden-batch reference (PD-GB) compared against a 13-run iPSC scale-up campaign from 1 L to 10 L — tracking differentiation-marker trajectories and each run's deviation from the golden profile.
