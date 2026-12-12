# RESULTS SUMMARY: four-additions sandbox (cause-tagged dormancy, supply-cut / active-removal, frontier growth, 1/f neutral baseline)

> Speculative computational modeling only. No clinical claims, no medical advice. SANDBOX test results / proposals (standing rule t81u): nothing here is adopted into the main model without explicit go-ahead. Every number is read from data/results.json.

## 1. What was run

- Engine: the forward-combined-run engine (bio-grounded 3D ecosystem, 24^3 grid, 7 organs, shared blood, cilia carpet, niche ledger, sponge OFF/ON, shocks, joint parameter variability), copied unchanged into engine/ and engine_v4/ (only the path to the v4 module folder was edited in the copy).
- Additions live in code/additions.py as a subclass of the S* tank; with all additions off it reproduces the forward run tank by tank. Preflight vs forward-combined-run/data/runs/FWD.pkl: BASE: overt 100% / dormant 100% / cleared 100% identical over 1200 tanks; SSTAR: overt 100% / dormant 100% / cleared 100% identical over 1200 tanks.
- Paired design: same seeds (cancer seed x 1000 + k), 120 seeds x 5 cancer types x sponge OFF/ON = 1200 paired tanks per arm, 11 arms. Runtime 11.0 min on 8 workers. Reconciliation failures: 0.
- 'Stuck' = 95% CI excludes 0 AND both seed halves (k < n/2, k >= n/2) agree on sign.

## 2. Arms (95% Wilson CIs; dormant/tank 95% normal CI)

| arm | P(overt) | P(fully cleared) | P(reservoir) | dormant/tank | dormant cell-months by tag: supply / arrest / immune |
|---|---|---|---|---|---|
| BASE | 19.50% [17.36%, 21.84%] | 51.75% [48.92%, 54.57%] | 43.92% | 0.959 [0.806, 1.112] | 21.4 / 58.6 / 20.0% |
| FRONTIER | 19.50% [17.36%, 21.84%] | 51.75% [48.92%, 54.57%] | 43.67% | 0.902 [0.758, 1.047] | 21.1 / 58.7 / 20.2% |
| FRONTIER_SSTAR | 0.00% [0.00%, 0.32%] | 52.25% [49.42%, 55.06%] | 47.75% | 1.093 [0.939, 1.247] | 23.5 / 54.0 / 22.5% |
| FRONTIER_SUPPLY_REMOVE | 17.42% [15.38%, 19.67%] | 54.08% [51.26%, 56.89%] | 41.42% | 0.671 [0.566, 0.776] | 18.9 / 59.7 / 21.5% |
| REMOVE | 17.83% [15.77%, 20.10%] | 53.50% [50.67%, 56.31%] | 42.17% | 0.747 [0.630, 0.863] | 19.4 / 59.5 / 21.0% |
| SSTAR | 0.00% [0.00%, 0.32%] | 52.25% [49.42%, 55.06%] | 47.75% | 1.093 [0.939, 1.247] | 23.5 / 54.0 / 22.5% |
| SSTAR_REMOVE | 0.00% [0.00%, 0.32%] | 55.08% [52.26%, 57.88%] | 44.92% | 0.833 [0.715, 0.950] | 21.8 / 54.9 / 23.4% |
| SSTAR_SUPPLY | 0.00% [0.00%, 0.32%] | 52.83% [50.00%, 55.64%] | 47.17% | 1.007 [0.873, 1.141] | 22.3 / 54.8 / 22.8% |
| SSTAR_SUPPLY_REMOVE | 0.00% [0.00%, 0.32%] | 55.92% [53.09%, 58.70%] | 44.08% | 0.771 [0.663, 0.879] | 21.1 / 55.4 / 23.6% |
| SUPPLY | 18.92% [16.80%, 21.23%] | 52.17% [49.34%, 54.98%] | 43.50% | 0.901 [0.761, 1.041] | 20.7 / 59.2 / 20.2% |
| SUPPLY_REMOVE | 17.42% [15.38%, 19.67%] | 54.08% [51.26%, 56.89%] | 41.75% | 0.713 [0.604, 0.823] | 19.1 / 59.7 / 21.2% |

Extra deaths by tag (supply / arrest / immune): FRONTIER_SUPPLY_REMOVE 153/216/64; REMOVE 65/228/66; SSTAR_REMOVE 90/261/86; SSTAR_SUPPLY 139/0/0; SSTAR_SUPPLY_REMOVE 202/253/81; SUPPLY 109/0/0; SUPPLY_REMOVE 162/220/66.

## 3. Paired differences vs BASE (points; same seeds)

| arm | dP(overt) | dP(fully cleared) | dP(reservoir) | d dormant/tank |
|---|---|---|---|---|
| FRONTIER | +0.00 [+0.00, +0.00] not stuck | +0.00 [+0.00, +0.00] not stuck | -0.25 [-0.62, +0.12] not stuck | -0.06 [-0.08, -0.03] stuck |
| FRONTIER_SSTAR | -19.50 [-21.74, -17.26] stuck | +0.50 [-0.83, +1.83] not stuck | +3.83 [+2.37, +5.30] stuck | +0.13 [+0.05, +0.22] stuck |
| FRONTIER_SUPPLY_REMOVE | -2.08 [-2.92, -1.24] stuck | +2.33 [+1.48, +3.19] stuck | -2.50 [-3.41, -1.59] stuck | -0.29 [-0.36, -0.22] stuck |
| REMOVE | -1.67 [-2.43, -0.91] stuck | +1.75 [+1.01, +2.49] stuck | -1.75 [-2.49, -1.01] stuck | -0.21 [-0.26, -0.16] stuck |
| SSTAR | -19.50 [-21.74, -17.26] stuck | +0.50 [-0.83, +1.83] not stuck | +3.83 [+2.37, +5.30] stuck | +0.13 [+0.05, +0.22] stuck |
| SSTAR_REMOVE | -19.50 [-21.74, -17.26] stuck | +3.33 [+1.81, +4.85] stuck | +1.00 [-0.58, +2.58] not stuck | -0.13 [-0.22, -0.03] stuck |
| SSTAR_SUPPLY | -19.50 [-21.74, -17.26] stuck | +1.08 [-0.31, +2.48] not stuck | +3.25 [+1.75, +4.75] stuck | +0.05 [-0.04, +0.14] not stuck |
| SSTAR_SUPPLY_REMOVE | -19.50 [-21.74, -17.26] stuck | +4.17 [+2.60, +5.73] stuck | +0.17 [-1.47, +1.80] not stuck | -0.19 [-0.29, -0.09] stuck |
| SUPPLY | -0.58 [-1.07, -0.09] stuck | +0.42 [+0.05, +0.78] stuck | -0.42 [-0.78, -0.05] stuck | -0.06 [-0.09, -0.02] stuck |
| SUPPLY_REMOVE | -2.08 [-2.92, -1.24] stuck | +2.33 [+1.48, +3.19] stuck | -2.17 [-3.02, -1.31] stuck | -0.25 [-0.31, -0.18] stuck |

## 4. Universal Decomposition R(C) = sum R(Ci) + R(I) (vs BASE, paired per tank)

| system | outcome | R(C) | parts R(Ci) | R(I) [95% CI] | seed halves | stuck | max abs parts-sum error |
|---|---|---|---|---|---|---|---|
| S* x supply-cut | overt_any | -19.500 | -19.500 + -0.583 (SSTAR | SUPPLY) | +0.583 [+0.094, +1.072] | +0.833 / +0.333 | yes | 0.0e+00 |
| S* x supply-cut | eliminated | +1.083 | +0.500 + +0.417 (SSTAR | SUPPLY) | +0.167 [-0.160, +0.493] | +0.333 / +0.000 | no | 0.0e+00 |
| S* x supply-cut | reservoir | +3.250 | +3.833 + -0.417 (SSTAR | SUPPLY) | -0.167 [-0.493, +0.160] | -0.500 / +0.167 | no | 0.0e+00 |
| S* x supply-cut | n_dormant | +0.048 | +0.134 + -0.058 (SSTAR | SUPPLY) | -0.028 [-0.060, +0.003] | -0.007 / -0.050 | no | 0.0e+00 |
| S* x active-removal | overt_any | -19.500 | -19.500 + -1.667 (SSTAR | REMOVE) | +1.667 [+0.906, +2.427] | +2.167 / +1.167 | yes | 0.0e+00 |
| S* x active-removal | eliminated | +3.333 | +0.500 + +1.750 (SSTAR | REMOVE) | +1.083 [+0.269, +1.898] | +0.833 / +1.333 | yes | 0.0e+00 |
| S* x active-removal | reservoir | +1.000 | +3.833 + -1.750 (SSTAR | REMOVE) | -1.083 [-1.930, -0.236] | -1.000 / -1.167 | yes | 0.0e+00 |
| S* x active-removal | n_dormant | -0.127 | +0.134 + -0.212 (SSTAR | REMOVE) | -0.048 [-0.088, -0.009] | -0.025 / -0.072 | yes | 0.0e+00 |
| supply-cut x active-removal | overt_any | -2.083 | -0.583 + -1.667 (SUPPLY | REMOVE) | +0.167 [-0.350, +0.683] | +0.333 / +0.000 | no | 0.0e+00 |
| supply-cut x active-removal | eliminated | +2.333 | +0.417 + +1.750 (SUPPLY | REMOVE) | +0.167 [-0.233, +0.567] | +0.167 / +0.167 | no | 0.0e+00 |
| supply-cut x active-removal | reservoir | -2.167 | -0.417 + -1.750 (SUPPLY | REMOVE) | +0.000 [-0.462, +0.462] | -0.167 / +0.167 | no | 0.0e+00 |
| supply-cut x active-removal | n_dormant | -0.246 | -0.058 + -0.212 (SUPPLY | REMOVE) | +0.025 [-0.003, +0.053] | +0.017 / +0.033 | no | 0.0e+00 |
| frontier x S* | overt_any | -19.500 | +0.000 + -19.500 (FRONTIER | SSTAR) | +0.000 [+0.000, +0.000] | +0.000 / +0.000 | no | 0.0e+00 |
| frontier x S* | eliminated | +0.500 | +0.000 + +0.500 (FRONTIER | SSTAR) | +0.000 [+0.000, +0.000] | +0.000 / +0.000 | no | 0.0e+00 |
| frontier x S* | reservoir | +3.833 | -0.250 + +3.833 (FRONTIER | SSTAR) | +0.250 [-0.115, +0.615] | +0.167 / +0.333 | no | 0.0e+00 |
| frontier x S* | n_dormant | +0.134 | -0.057 + +0.134 (FRONTIER | SSTAR) | +0.057 [+0.029, +0.084] | +0.063 / +0.050 | yes | 0.0e+00 |
| frontier x (supply-cut+removal) | overt_any | -2.083 | +0.000 + -2.083 (FRONTIER | SUPPLY_REMOVE) | +0.000 [+0.000, +0.000] | +0.000 / +0.000 | no | 0.0e+00 |
| frontier x (supply-cut+removal) | eliminated | +2.333 | +0.000 + +2.333 (FRONTIER | SUPPLY_REMOVE) | +0.000 [+0.000, +0.000] | +0.000 / +0.000 | no | 0.0e+00 |
| frontier x (supply-cut+removal) | reservoir | -2.500 | -0.250 + -2.167 (FRONTIER | SUPPLY_REMOVE) | -0.083 [-0.449, +0.282] | -0.333 / +0.167 | no | 0.0e+00 |
| frontier x (supply-cut+removal) | n_dormant | -0.288 | -0.057 + -0.246 (FRONTIER | SUPPLY_REMOVE) | +0.014 [-0.009, +0.037] | +0.008 / +0.020 | no | 0.0e+00 |
| S* x supply-cut x active-removal | overt_any | -19.500 | -19.500 + -0.583 + -1.667 (SSTAR | SUPPLY | REMOVE) | +2.250 [+1.186, +3.314] | +3.000 / +1.500 | yes | 0.0e+00 |
| S* x supply-cut x active-removal | eliminated | +4.167 | +0.500 + +0.417 + +1.750 (SSTAR | SUPPLY | REMOVE) | +1.500 [+0.551, +2.449] | +1.333 / +1.667 | yes | 0.0e+00 |
| S* x supply-cut x active-removal | reservoir | +0.167 | +3.833 + -0.417 + -1.750 (SSTAR | SUPPLY | REMOVE) | -1.500 [-2.504, -0.496] | -1.667 / -1.333 | yes | 0.0e+00 |
| S* x supply-cut x active-removal | n_dormant | -0.188 | +0.134 + -0.058 + -0.212 (SSTAR | SUPPLY | REMOVE) | -0.052 [-0.110, +0.007] | -0.032 / -0.072 | no | 0.0e+00 |

Units: points for probabilities, cells for n_dormant.

## 5. 1/f neutral baseline (bootstrap 95% CIs over tanks)

| metric | BASE (well-mixed) | FRONTIER | NEUTRAL null |
|---|---|---|---|
| p_overt | 0.195 [0.173, 0.221] | 0.195 [0.171, 0.217] | 0.182 [0.161, 0.208] |
| p_cleared | 0.517 [0.493, 0.545] | 0.517 [0.491, 0.543] | 0.686 [0.659, 0.709] |
| dorm_per_tank | 0.959 [0.820, 1.103] | 0.902 [0.768, 1.054] | 0.596 [0.510, 0.672] |
| overt_dispersion | 18.744 [11.934, 24.973] | 12.795 [8.948, 16.554] | 10.617 [6.469, 14.866] |
| organ_tvd_vs_anatomy | 0.512 [0.485, 0.558] | 0.501 [0.473, 0.545] | 0.053 [0.050, 0.165] |
| dormant_24mo_persistence | 0.322 [0.283, 0.364] | 0.343 [0.308, 0.376] | 0.328 [0.286, 0.371] |
| exit_hazard_ratio_early_vs_late | 4.315 [3.639, 5.294] | 4.097 [3.326, 4.837] | 1.798 [1.595, 1.965] |
| psd_slope_beta | 1.348 [1.326, 1.391] | 1.348 [1.310, 1.379] | 1.428 [1.389, 1.455] |
| lesion_tail_alpha | 0.565 [0.538, 0.590] | 0.422 [0.400, 0.443] | 0.561 [0.547, 0.577] |
| psd_slope_shuffled (batching/white surrogate) | -0.031 | -0.027 | -0.029 |
| lesion N(>=s) vs 1/s linear R^2 | 0.676 | 0.769 | 0.564 |
| lesions pooled | 1074 | 927 | 878 |

## 6. Parameters

Grounded / inherited (unchanged from the forward run): all engine parameters (params_calibrated.json, organ_properties.json ICRP 89 masses/flows/pO2, bio couplings, S* = W/J 9, loop from month 1, gate 0.65), dorm_clear_p, mass_growth, mass_K, reseed rate, niche slots, wake_o2, imm_res, BIO.UPT_SHARE.

Assumed / exploratory (new in this sandbox): kappa_s = 1.0 (supply-cut: extra death hazard = 1 x dorm_clear_p on SUPPLY-tagged cells, wake x 1/2); kappa_r = 1.0 (active removal: extra death hazard = 1 x dorm_clear_p x (1-0.5 evasion) on all dormant cells); cause-tag attribution rule (three log-brakes, see code/additions.py docstring); frontier rim thickness delta = 1 mass unit, lesion radius scale (m/mass_K)^(1/3) x one voxel, 26-direction boundary probe; neutral null: rates pooled per cancer x sponge from BASE, anatomy-only organ choice, stochastic logistic lesion drift, lesions persist at >= 1 cell.

## 7. Reproduce

python3 code/run_sandbox.py <seeds_per_type> data/main_run.pkl 5 8 ; python3 code/analyze.py ; python3 code/make_docs.py

## 8. Batching-artifact check

100 BASE tanks (k < 10) were re-run with a different task split (chunk 1 instead of 5, 3 workers instead of 8). End-state hashes were identical in 100 of 100 tanks. The counter-based RNG makes results independent of how the work is split into batches.

## 9. Reading the results (sandbox proposals, not adopted)

1. **Cause-tagged dormancy.** At BASE, dormant cell-months were tagged 58.6% cell-cycle arrest, 21.4% supply and 20.0% immune. S* moves a little toward supply (23.5%) and immune (22.5%) because it holds cells longer in organs. In every arm, arrest-tagged cells are most of what is left. Tags change no outcome by themselves: BASE and SSTAR stay identical to the forward run.
2. **Clearing rules beside holds.** S* alone gave overt −19.50 points (stuck) with no significant clearance gain (+0.50 [−0.83, +1.83], not stuck), and the reservoir grew (+3.83, stuck). That is hiding, not clearing. Active removal alone gave +1.75 [+1.01, +2.49] points cleared (stuck). Supply-cut alone gave +0.42 [+0.05, +0.78] (stuck). Hold + supply-cut + removal gave +4.17 [+2.60, +5.73] cleared (stuck) with 0% overt, and the reservoir went back to BASE level (+0.17, not stuck).
3. **Universal Decomposition.** S* × active-removal has a positive cross-term on clearance, R(I) = +1.08 [+0.27, +1.90] points (stuck). For the three-part system, R(I) = +1.50 [+0.55, +2.45] (stuck). Holding cells in place lets removal reach them. Supply-cut × removal is additive (R(I) = +0.17 [−0.23, +0.57]). The overt R(I) values for S* systems are a floor effect, because S* already reaches 0%. The parts add back exactly in every row (max error 0).
4. **Frontier growth.** Overt and cleared were identical to BASE in every paired tank (Δ = 0.00). Dormant cells per tank fell by 0.06 [0.03, 0.08] (stuck). The lesion-size distribution has a heavier tail (Hill α 0.42 [0.40, 0.44] vs 0.565 [0.54, 0.59]). In this engine, lesion size feeds only signal and reseeding, so frontier growth changes lesion shape statistics but not the headline outcomes.
5. **1/f neutral baseline.** These differ clearly from neutral drift:
   - organ tropism: distance from anatomy-only shares 0.51 vs 0.05
   - dormancy memory: exit hazard in months 1–12 vs later, 4.3 [3.6, 5.3] vs 1.8 [1.6, 2.0]
   - persistence of the reservoir: the memoryless null clears 68.6% vs 51.7%

   These do not differ from neutral:
   - temporal spectrum of the active-cell census (slope β 1.35 vs neutral 1.43, both roughly 1/f^1.4, from shedding and accumulation; shuffled surrogate ≈ 0, so it is not a batching artifact)
   - well-mixed lesion-size tail (α 0.565 vs 0.561)

   Overdispersion of overt counts is higher than neutral but the CIs overlap (18.7 [11.9, 25.0] vs 10.6 [6.5, 14.9]). No arm's lesion sizes follow a 1/f law: the R² of N(≥s) vs 1/s is 0.56–0.77, far below the ≥ 0.98 that Williams et al. 2016 (Nature Genetics) used for neutral tumours.

Caveats: 1,200 paired tanks per arm, so arm-level Wilson CIs are about ±2–3 points (the forward run used 8,000). Paired contrasts are tight. κ_s = κ_r = 1 is a single assumed dose with no dose ladder. The cause-tag rule is an attribution assumption. The frontier radius scale is assumed. The neutral null pools heterogeneous groups, which explains its early/late hazard ratio of 1.8 instead of 1.
