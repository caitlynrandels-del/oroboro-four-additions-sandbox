# Oroboro four-additions sandbox (speculative modeling)

**Scope note: speculative computational modeling only. No clinical claims and no medical advice.** Several new parameters in this sandbox are assumed, labelled values (see "Caveat" below). The numbers describe how the model behaves under those assumptions, not how biology behaves.

## What this is
A sandbox test of four additions to the bio-grounded 3D metastasis-ecosystem model used in the forward combined run (24^3 grid, 7 organs, shared blood). The engine was copied unchanged into a separate folder; the original model, its parameters and earlier results were not changed. With all four additions switched off, the sandbox reproduces the forward run tank by tank (BASE and SSTAR: 100% identical overt, dormant and cleared outcomes over 1,200 tanks).

Design: paired seeds (cancer seed x 1000 + k), 120 seeds x 5 cancer types x sponge OFF/ON = 1,200 paired tanks per arm, 11 arms. "Stuck" means the 95% CI excludes 0 and both seed halves agree on the sign.

The four additions:
1. **Cause-tagged dormancy** - each dormant cell-month is labelled by cause: supply (vascular/metabolic), cell-cycle arrest, or immune suppression, instead of one uniform hold state.
2. **Supply-cut and active-removal clearing rules** run beside the hold rule S*, to compare overt suppression with reservoir clearance.
3. **Spatial frontier dynamics** - lesion growth confined to the outer rim of each lesion instead of well-mixed growth.
4. **1/f neutral baseline** - a neutral-drift null model (identical cells, fixed probabilities, anatomy-only organ choice) plus a batching-artifact check.

## Headline results (from `data/results.json`)
- **Cause tags (BASE):** dormant cell-months were 58.6% cell-cycle arrest, 21.4% supply and 20.0% immune. Arrest-tagged cells are most of what remains in every arm. Tags alone change no outcome.
- **Holding vs clearing (paired change vs BASE):** S* alone gives overt -19.50 points (stuck) but fully cleared only +0.50 [-0.83, +1.83] (not stuck), while the reservoir grows +3.83 points (stuck): containment, not clearance. Active removal alone: cleared +1.75 [+1.01, +2.49] (stuck). Supply-cut alone: cleared +0.42 [+0.05, +0.78] (stuck). S* + supply-cut + active removal: 0% overt and cleared +4.17 [+2.60, +5.73] (stuck), with the reservoir back at BASE level (+0.17, not stuck).
- **Universal Decomposition** R(C) = sum R(Ci) + R(I): S* x active removal, clearance interaction R(I) = +1.08 [+0.27, +1.90] points (stuck). S* x supply-cut x active removal, R(I) = +1.50 [+0.55, +2.45] (stuck). Supply-cut x removal is additive (R(I) = +0.17 [-0.23, +0.57]). The parts add back exactly in every row (max error 0).
- **Frontier growth:** overt and fully cleared outcomes are identical to BASE in every paired tank (change 0.00). Dormant cells per tank fall by 0.06 [0.03, 0.08] (stuck), and the lesion-size tail gets heavier (Hill alpha 0.42 [0.40, 0.44] vs 0.565 [0.54, 0.59]).
- **1/f neutral baseline:** organ tropism (distance from anatomy-only shares 0.51 vs 0.05), dormancy memory (early/late exit hazard ratio 4.3 [3.6, 5.3] vs 1.8 [1.6, 2.0]) and reservoir persistence (null clears 68.6% vs 51.7%) differ clearly from neutral drift. The temporal spectrum of the active-cell census (slope beta 1.35 vs neutral 1.43) and the well-mixed lesion-size tail (alpha 0.565 vs 0.561) do not. No arm's lesion sizes follow a 1/f law (R^2 of N(>=s) vs 1/s is 0.56-0.77). Re-running 100 BASE tanks with a different task split gave identical end states in 100 of 100 tanks, so the results are not a batching artifact.

## Caveat
The sandbox uses 1,200 paired tanks per arm (the forward run used 8,000), so arm-level Wilson CIs are about +/-2-3 points; paired contrasts are tighter. The clearing strengths kappa_s = kappa_r = 1 are a single assumed dose with no dose ladder. The cause-tag attribution rule and the frontier radius scale are assumptions. The neutral null pools heterogeneous groups. These are sandbox proposals, not adopted into the main model. Speculative modeling only.

## Files
- `README_PLAIN.md` - plain-language summary.
- `RESULTS_SUMMARY.md` - all arms, paired differences, decomposition table, neutral-baseline table, parameters (generated from `data/results.json`).
- `code/` - additions layer (`additions.py`), runner (`run_sandbox.py`), neutral null (`neutral_null.py`), analysis and charts (`analyze.py`), document generator (`make_docs.py`).
- `params/` - arm definitions (`arms.json`) and the interpretation notes (`interpretation.md`).
- `data/` - `results.json`, `arm_summary.csv`, `paired_vs_base.csv`, `universal_decomposition.csv`.
- `charts/` - 4 charts as `.svg` files that wrap the original PNG (the upload interface stores text only).
- `SKIPPED_FILES.md` - what was not uploaded, and why.

Reproduce (needs the engine copy, not included here): `python3 code/run_sandbox.py <seeds_per_type> data/main_run.pkl 5 8 ; python3 code/analyze.py ; python3 code/make_docs.py`

Note: in the published copies of `RESULTS_SUMMARY.md` and `code/make_docs.py`, one personal name in the header note was removed for a science-only write-up; no numbers or other text were changed.

## Related repositories
- [oroboro-forward-combined-run](https://github.com/caitlynrandels-del/oroboro-forward-combined-run) - the forward combined run whose engine and S* hold rule this sandbox builds on.
- [oroboro-combined-analysis](https://github.com/caitlynrandels-del/oroboro-combined-analysis) - combined analysis across the earlier runs.
