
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
