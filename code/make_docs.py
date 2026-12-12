#!/usr/bin/env python3
"""Writes RESULTS_SUMMARY.md (technical) from data/results.json. Speculative modeling only; no clinical claims."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(HERE, "..", "data", "results.json")))
pc = lambda x: f"{100*x:.2f}%"; pp = lambda x: f"{100*x:+.2f}"
L = ["# RESULTS SUMMARY: four-additions sandbox (cause-tagged dormancy, supply-cut / active-removal, frontier growth, 1/f neutral baseline)", "",
     "> Speculative computational modeling only. No clinical claims, no medical advice. SANDBOX test results / proposals (standing rule t81u): nothing here is adopted into the main model without explicit go-ahead. Every number is read from data/results.json.", "",
     "## 1. What was run", "",
     f"- Engine: the forward-combined-run engine (bio-grounded 3D ecosystem, 24^3 grid, 7 organs, shared blood, cilia carpet, niche ledger, sponge OFF/ON, shocks, joint parameter variability), copied unchanged into engine/ and engine_v4/ (only the path to the v4 module folder was edited in the copy).",
     f"- Additions live in code/additions.py as a subclass of the S* tank; with all additions off it reproduces the forward run tank by tank. Preflight vs forward-combined-run/data/runs/FWD.pkl: " + "; ".join(f"{a}: overt {v['overt_eq']*100:.0f}% / dormant {v['dorm_eq']*100:.0f}% / cleared {v['cleared_eq']*100:.0f}% identical over {v['n']} tanks" for a, v in R["preflight_vs_forward_run"].items()) + ".",
     f"- Paired design: same seeds (cancer seed x 1000 + k), {R['n_seeds_per_type']} seeds x 5 cancer types x sponge OFF/ON = {R['tanks_per_arm']} paired tanks per arm, 11 arms. Runtime {R['runtime_s']/60:.1f} min on 8 workers. Reconciliation failures: {R['recon_fail_total']}.",
     "- 'Stuck' = 95% CI excludes 0 AND both seed halves (k < n/2, k >= n/2) agree on sign.", "",
     "## 2. Arms (95% Wilson CIs; dormant/tank 95% normal CI)", "", "| arm | P(overt) | P(fully cleared) | P(reservoir) | dormant/tank | dormant cell-months by tag: supply / arrest / immune |", "|---|---|---|---|---|---|"]
for r in R["arm_summary"]:
    L.append(f"| {r['arm']} | {pc(r['overt_any'])} [{pc(r['overt_any_lo'])}, {pc(r['overt_any_hi'])}] | {pc(r['eliminated'])} [{pc(r['eliminated_lo'])}, {pc(r['eliminated_hi'])}] | {pc(r['reservoir'])} | {r['n_dormant']:.3f} [{r['n_dormant_lo']:.3f}, {r['n_dormant_hi']:.3f}] | {100*r['tag_share_cm_supply']:.1f} / {100*r['tag_share_cm_arrest']:.1f} / {100*r['tag_share_cm_immune']:.1f}% |")
L += ["", "Extra deaths by tag (supply / arrest / immune): " + "; ".join(f"{r['arm']} {r['extra_kills_supply']}/{r['extra_kills_arrest']}/{r['extra_kills_immune']}" for r in R["arm_summary"] if r['extra_kills_supply'] + r['extra_kills_arrest'] + r['extra_kills_immune'] > 0) + ".", "",
      "## 3. Paired differences vs BASE (points; same seeds)", "", "| arm | dP(overt) | dP(fully cleared) | dP(reservoir) | d dormant/tank |", "|---|---|---|---|---|"]
for a, d in R["paired_vs_base"].items():
    f = lambda o, s=100: f"{d[o]['est']*s:+.2f} [{d[o]['lo']*s:+.2f}, {d[o]['hi']*s:+.2f}] {'stuck' if d[o]['stuck'] else 'not stuck'}"
    L.append(f"| {a} | {f('overt_any')} | {f('eliminated')} | {f('reservoir')} | {f('n_dormant',1)} |")
L += ["", "## 4. Universal Decomposition R(C) = sum R(Ci) + R(I) (vs BASE, paired per tank)", "", "| system | outcome | R(C) | parts R(Ci) | R(I) [95% CI] | seed halves | stuck | max abs parts-sum error |", "|---|---|---|---|---|---|---|---|"]
for u in R["universal_decomposition"]:
    s = 1 if u["outcome"] == "n_dormant" else 100; parts = " + ".join(f"{u[k]*s:+.3f}" for k in ("R_C1", "R_C2", "R_C3") if u[k] == u[k] and u[k] is not None)
    L.append(f"| {u['system']} | {u['outcome']} | {u['R_C']*s:+.3f} | {parts} ({u['parts']}) | {u['R_I']*s:+.3f} [{u['R_I_lo']*s:+.3f}, {u['R_I_hi']*s:+.3f}] | {u['R_I_half1']*s:+.3f} / {u['R_I_half2']*s:+.3f} | {'yes' if u['R_I_stuck'] else 'no'} | {u['parts_sum_check']:.1e} |")
L += ["", "Units: points for probabilities, cells for n_dormant.", "", "## 5. 1/f neutral baseline (bootstrap 95% CIs over tanks)", "", "| metric | BASE (well-mixed) | FRONTIER | NEUTRAL null |", "|---|---|---|---|"]
N = R["neutral"]; ks = ["p_overt", "p_cleared", "dorm_per_tank", "overt_dispersion", "organ_tvd_vs_anatomy", "dormant_24mo_persistence", "exit_hazard_ratio_early_vs_late", "psd_slope_beta", "lesion_tail_alpha"]
for k in ks:
    L.append(f"| {k} | " + " | ".join(f"{N[m][k]['est']:.3f} [{N[m][k]['lo']:.3f}, {N[m][k]['hi']:.3f}]" for m in N) + " |")
L.append("| psd_slope_shuffled (batching/white surrogate) | " + " | ".join(f"{N[m]['psd_slope_shuffled']:.3f}" for m in N) + " |")
L.append("| lesion N(>=s) vs 1/s linear R^2 | " + " | ".join(f"{N[m]['lesion_1overs_R2']:.3f}" for m in N) + " |")
L.append("| lesions pooled | " + " | ".join(f"{N[m]['lesions']}" for m in N) + " |")
L += ["", "## 6. Parameters", "", "Grounded / inherited (unchanged from the forward run): all engine parameters (params_calibrated.json, organ_properties.json ICRP 89 masses/flows/pO2, bio couplings, S* = W/J 9, loop from month 1, gate 0.65), dorm_clear_p, mass_growth, mass_K, reseed rate, niche slots, wake_o2, imm_res, BIO.UPT_SHARE.", "",
      "Assumed / exploratory (new in this sandbox): kappa_s = 1.0 (supply-cut: extra death hazard = 1 x dorm_clear_p on SUPPLY-tagged cells, wake x 1/2); kappa_r = 1.0 (active removal: extra death hazard = 1 x dorm_clear_p x (1-0.5 evasion) on all dormant cells); cause-tag attribution rule (three log-brakes, see code/additions.py docstring); frontier rim thickness delta = 1 mass unit, lesion radius scale (m/mass_K)^(1/3) x one voxel, 26-direction boundary probe; neutral null: rates pooled per cancer x sponge from BASE, anatomy-only organ choice, stochastic logistic lesion drift, lesions persist at >= 1 cell.", "",
      "## 7. Reproduce", "", "python3 code/run_sandbox.py <seeds_per_type> data/main_run.pkl 5 8 ; python3 code/analyze.py ; python3 code/make_docs.py", ""]
open(os.path.join(HERE, "..", "RESULTS_SUMMARY.md"), "w").write("\n".join(L)); print("ok")
