#!/usr/bin/env python3
"""Analysis of the four-additions sandbox run. Speculative modeling only; no clinical claims."""
import os, sys, json, math, pickle
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import neutral_null as N, mdb, bio as BIO
from eco import OI, NO, ORG
D = os.path.join(HERE, "..", "data"); C = os.path.join(HERE, "..", "charts")
d = pickle.load(open(os.path.join(D, "main_run.pkl"), "rb")); df = pd.DataFrame(d["rows"]); NK = d["n"]
df["overt_any"] = (df.overt > 0).astype(float); df["eliminated"] = ((df.overt == 0) & (df.dorm == 0) & (df.spg == 0)).astype(float)
df["reservoir"] = ((df.dorm + df.spg) > 0).astype(float); df["n_dormant"] = df.dorm.astype(float)
OUT = ["overt_any", "eliminated", "reservoir", "n_dormant"]; KEY = ["cancer", "k", "sponge"]
def wil(x, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = x / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den; return (c - h, c + h)
A = {a: g.set_index(KEY).sort_index() for a, g in df.groupby("arm")}; idx = A["BASE"].index
res = dict(n_seeds_per_type=NK, tanks_per_arm=len(idx), runtime_s=d["runtime"])
# --- preflight vs forward-combined-run FWD.pkl (BASE and SSTAR must be identical tank by tank)
F = pd.DataFrame(pickle.load(open("/workspace/forward-combined-run/data/runs/FWD.pkl", "rb"))["rows"]); F = F[F.k < NK]
pf = {}
for a in ("BASE", "SSTAR"):
    y = F[F.arm == a].set_index(KEY).sort_index().loc[idx]; x = A[a]
    pf[a] = dict(n=len(x), overt_eq=float((x.overt.values == y.overt.values).mean()), dorm_eq=float((x.dorm.values == y.dorm_alive.values).mean()), cleared_eq=float((x.cleared.values == y.cleared.values).mean()))
res["preflight_vs_forward_run"] = pf; res["recon_fail_total"] = int(df.recon_fail.sum())
# --- arm summary
rows = []
for a, X in A.items():
    n = len(X); r = dict(arm=a, tanks=n)
    for o in ("overt_any", "eliminated", "reservoir"):
        x = X[o].sum(); lo, hi = wil(x, n); r[o] = x / n; r[o + "_lo"] = lo; r[o + "_hi"] = hi
    m = X.n_dormant.mean(); s = X.n_dormant.std(ddof=1) / math.sqrt(n); r.update(n_dormant=m, n_dormant_lo=m - 1.96 * s, n_dormant_hi=m + 1.96 * s)
    tc = np.array(X.tag_cm.tolist()).sum(0); te = np.array(X.tag_end.tolist()).sum(0); kt = np.array(X.kill_tag.tolist()).sum(0)
    r.update(tag_share_cm_supply=tc[0] / max(tc.sum(), 1), tag_share_cm_arrest=tc[1] / max(tc.sum(), 1), tag_share_cm_immune=tc[2] / max(tc.sum(), 1),
             tag_end_supply=int(te[0]), tag_end_arrest=int(te[1]), tag_end_immune=int(te[2]), extra_kills_supply=int(kt[0]), extra_kills_arrest=int(kt[1]), extra_kills_immune=int(kt[2]),
             overt_pref_share=X.pref.sum() / max(X.overt.sum(), 1), secondary_cells_per_tank=X.kids.mean())
    rows.append(r)
S = pd.DataFrame(rows).set_index("arm"); S.to_csv(os.path.join(D, "arm_summary.csv")); res["arm_summary"] = S.reset_index().to_dict("records")
# --- paired contrasts with split-half
half = (np.array([k for _, k, _ in idx]) < NK // 2)
def contrast(w):   # w: dict arm->coef ; returns per-outcome stats
    out = {}
    for o in OUT:
        v = sum(c * A[a][o].values for a, c in w.items()); n = len(v); m = v.mean(); se = v.std(ddof=1) / math.sqrt(n)
        h1, h2 = v[half].mean(), v[~half].mean(); lo, hi = m - 1.96 * se, m + 1.96 * se
        out[o] = dict(est=m, lo=lo, hi=hi, half1=h1, half2=h2, stuck=bool((lo > 0 or hi < 0) and np.sign(h1) == np.sign(h2) and h1 != 0))
    return out
pairs = {a: contrast({a: 1, "BASE": -1}) for a in A if a != "BASE"}; res["paired_vs_base"] = pairs
pr = [dict(arm=a, outcome=o, **v) for a, dd in pairs.items() for o, v in dd.items()]; pd.DataFrame(pr).to_csv(os.path.join(D, "paired_vs_base.csv"), index=False)
# --- Universal Decomposition
UD = []
def ud2(name, a, b, ab, base="BASE"):
    for o in OUT:
        R = {x: A[x][o].values for x in (a, b, ab, base)}
        RA = R[a] - R[base]; RB = R[b] - R[base]; RC = R[ab] - R[base]; RI = RC - RA - RB
        n = len(RI); ci = lambda v: (v.mean(), v.mean() - 1.96 * v.std(ddof=1) / math.sqrt(n), v.mean() + 1.96 * v.std(ddof=1) / math.sqrt(n))
        e, lo, hi = ci(RI); h1, h2 = RI[half].mean(), RI[~half].mean()
        chk = float(np.max(np.abs(RC - (RA + RB + RI))))
        UD.append(dict(system=name, outcome=o, R_C=RC.mean(), R_C1=RA.mean(), R_C2=RB.mean(), R_C3=np.nan, R_I=e, R_I_lo=lo, R_I_hi=hi, R_I_half1=h1, R_I_half2=h2,
                       R_I_stuck=bool((lo > 0 or hi < 0) and np.sign(h1) == np.sign(h2) and h1 != 0), parts_sum_check=chk, parts=f"{a} | {b}"))
ud2("S* x supply-cut", "SSTAR", "SUPPLY", "SSTAR_SUPPLY"); ud2("S* x active-removal", "SSTAR", "REMOVE", "SSTAR_REMOVE"); ud2("supply-cut x active-removal", "SUPPLY", "REMOVE", "SUPPLY_REMOVE")
ud2("frontier x S*", "FRONTIER", "SSTAR", "FRONTIER_SSTAR"); ud2("frontier x (supply-cut+removal)", "FRONTIER", "SUPPLY_REMOVE", "FRONTIER_SUPPLY_REMOVE")
for o in OUT:   # three-part: S* + supply + removal ; R(I) = all cross terms
    R = {x: A[x][o].values - A["BASE"][o].values for x in ("SSTAR", "SUPPLY", "REMOVE", "SSTAR_SUPPLY_REMOVE")}
    RI = R["SSTAR_SUPPLY_REMOVE"] - R["SSTAR"] - R["SUPPLY"] - R["REMOVE"]; n = len(RI); se = RI.std(ddof=1) / math.sqrt(n); h1, h2 = RI[half].mean(), RI[~half].mean()
    UD.append(dict(system="S* x supply-cut x active-removal", outcome=o, R_C=R["SSTAR_SUPPLY_REMOVE"].mean(), R_C1=R["SSTAR"].mean(), R_C2=R["SUPPLY"].mean(), R_C3=R["REMOVE"].mean(),
                   R_I=RI.mean(), R_I_lo=RI.mean() - 1.96 * se, R_I_hi=RI.mean() + 1.96 * se, R_I_half1=h1, R_I_half2=h2,
                   R_I_stuck=bool((abs(RI.mean()) > 1.96 * se) and np.sign(h1) == np.sign(h2) and h1 != 0),
                   parts_sum_check=float(np.max(np.abs(R["SSTAR_SUPPLY_REMOVE"] - (R["SSTAR"] + R["SUPPLY"] + R["REMOVE"] + RI)))), parts="SSTAR | SUPPLY | REMOVE"))
U = pd.DataFrame(UD); U.to_csv(os.path.join(D, "universal_decomposition.csv"), index=False); res["universal_decomposition"] = UD
# --- neutral null
B = df[df.arm == "BASE"]; NR = []
for (can, sp), g in B.groupby(["cancer", "sponge"]):
    Pm, kr = N.rates(g.to_dict("records"))
    for k in g.k: x = N.sim(can, int(k), "ON" if sp else "OFF", Pm, kr); x.update(cancer=can, k=int(k), sponge=sp); NR.append(x)
Nn = pd.DataFrame(NR); Nn["overt_any"] = (Nn.overt > 0).astype(float); Nn["eliminated"] = ((Nn.overt == 0) & (Nn.dorm == 0) & (Nn.spg == 0)).astype(float)
pickle.dump(NR, open(os.path.join(D, "neutral_null_tanks.pkl"), "wb"))
rng = np.random.default_rng(2026)
def boot(f, X, nb=300):
    v = f(X); n = len(X); bs = [f(X.iloc[rng.integers(0, n, n)]) for _ in range(nb)]; return dict(est=float(v), lo=float(np.nanpercentile(bs, 2.5)), hi=float(np.nanpercentile(bs, 97.5)))
def disp(X): v = X.overt.values.astype(float); return v.var(ddof=1) / max(v.mean(), 1e-9)
def tvd(X):
    out = []
    for can, g in X.groupby("cancer"):
        orgs = [OI[o] for o in mdb.ORGANS[can]]; w = BIO.UPT_SHARE[orgs]; w = w / w.sum(); c = np.array(g.colo_o.tolist()).sum(0)[orgs]
        if c.sum() > 0: out.append(0.5 * np.abs(c / c.sum() - w).sum())
    return np.mean(out)
def persist(X):
    dur = np.concatenate(X.dur.values); return float((dur >= 24).mean()) if len(dur) else np.nan
def early_late(X):   # exit hazard first 12 months of dormancy vs later (memory test; neutral = 1)
    dur = np.concatenate(X.dur.values).astype(float); cen = np.concatenate(X.cens.values)
    ev1 = ((dur <= 12) & ~cen).sum(); ex1 = np.minimum(dur, 12).sum(); ev2 = ((dur > 12) & ~cen).sum(); ex2 = np.maximum(dur - 12, 0).sum()
    return (ev1 / max(ex1, 1)) / max(ev2 / max(ex2, 1), 1e-12)
def psd_slope(X, shuffle=False):
    S = []; 
    for a in X.act.values:
        a = np.asarray(a, float)
        if a.std() == 0: continue
        if shuffle: a = rng.permutation(a)
        a = a - np.polyval(np.polyfit(np.arange(120), a, 1), np.arange(120)); p = np.abs(np.fft.rfft(a)) ** 2; S.append(p[1:] / p[1:].sum())
    if not S: return np.nan
    f = np.fft.rfftfreq(120)[1:]; m = np.mean(S, 0); return float(-np.polyfit(np.log(f), np.log(m), 1)[0])
def tail_alpha(X):   # Hill MLE of P(S>=s) ~ s^-alpha for lesion sizes s >= 2
    s = np.concatenate([np.asarray(v, float) for v in X.les_mass.values]); s = s[s >= 2]
    return float(len(s) / np.log(s / 2).sum()) if len(s) > 5 else np.nan
def r2_inv(X):   # Williams-style: cumulative N(>=s) vs 1/s linear fit R^2
    s = np.sort(np.concatenate([np.asarray(v, float) for v in X.les_mass.values])); s = s[s >= 2]
    if len(s) < 10: return np.nan
    grid = np.quantile(s, np.linspace(0.05, 0.95, 30)); Nn_ = np.array([(s >= q).sum() for q in grid]); x = 1 / grid
    c = np.polyfit(x, Nn_, 1); pr = np.polyval(c, x); return float(1 - ((Nn_ - pr) ** 2).sum() / ((Nn_ - Nn_.mean()) ** 2).sum())
NEU = {}
for nm, X in (("BASE (well-mixed)", A["BASE"].reset_index()), ("FRONTIER", A["FRONTIER"].reset_index()), ("NEUTRAL null", Nn)):
    NEU[nm] = dict(p_overt=boot(lambda Y: Y.overt_any.mean(), X), p_cleared=boot(lambda Y: Y.eliminated.mean(), X), dorm_per_tank=boot(lambda Y: Y.dorm.mean(), X),
                   overt_dispersion=boot(disp, X), organ_tvd_vs_anatomy=boot(tvd, X, 200), dormant_24mo_persistence=boot(persist, X, 200),
                   exit_hazard_ratio_early_vs_late=boot(early_late, X, 200), psd_slope_beta=boot(psd_slope, X, 100), psd_slope_shuffled=float(psd_slope(X, True)),
                   lesion_tail_alpha=boot(tail_alpha, X, 200), lesion_1overs_R2=float(r2_inv(X)), lesions=int(sum(len(v) for v in X.les_mass.values)))
res["neutral"] = NEU
json.dump(res, open(os.path.join(D, "results.json"), "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
# --- charts
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
order = ["BASE", "SSTAR", "SUPPLY", "REMOVE", "SUPPLY_REMOVE", "SSTAR_SUPPLY", "SSTAR_REMOVE", "SSTAR_SUPPLY_REMOVE", "FRONTIER", "FRONTIER_SSTAR", "FRONTIER_SUPPLY_REMOVE"]
Sx = S.loc[order]; y = np.arange(len(order))
fig, ax = plt.subplots(1, 2, figsize=(11, 5.5), sharey=True)
for j, (o, lab, col) in enumerate((("overt_any", "Visible tumor (P overt) %", "#c0504d"), ("eliminated", "Fully cleared %", "#4f81bd"))):
    v = Sx[o] * 100; ax[j].barh(y, v, color=col, xerr=[v - Sx[o + "_lo"] * 100, Sx[o + "_hi"] * 100 - v]); ax[j].set_title(lab); ax[j].grid(axis="x", alpha=.3)
ax[0].set_yticks(y); ax[0].set_yticklabels(order); ax[0].invert_yaxis(); fig.suptitle("Arms (paired seeds, 95% Wilson CIs) - speculative model"); fig.tight_layout(); fig.savefig(os.path.join(C, "arms_overt_cleared.png"), dpi=130); plt.close()
fig, ax = plt.subplots(figsize=(10, 5)); tg = Sx[["tag_share_cm_supply", "tag_share_cm_arrest", "tag_share_cm_immune"]] * 100; left = np.zeros(len(order))
for c, col, lab in zip(tg.columns, ("#9bbb59", "#8064a2", "#f79646"), ("supply", "cell-cycle arrest", "immune")): ax.barh(y, tg[c], left=left, color=col, label=lab); left += tg[c].values
ax.set_yticks(y); ax.set_yticklabels(order); ax.invert_yaxis(); ax.set_xlabel("% of dormant cell-months by cause tag"); ax.legend(); fig.tight_layout(); fig.savefig(os.path.join(C, "dormancy_cause_tags.png"), dpi=130); plt.close()
u = U[U.outcome.isin(["overt_any", "eliminated"])]; fig, ax = plt.subplots(figsize=(10, 5.5)); lbl = [f"{s} | {o}" for s, o in zip(u.system, u.outcome)]; yy = np.arange(len(u))
ax.errorbar(u.R_I * 100, yy, xerr=[(u.R_I - u.R_I_lo) * 100, (u.R_I_hi - u.R_I) * 100], fmt="o", color="k"); ax.axvline(0, color="grey"); ax.set_yticks(yy); ax.set_yticklabels(lbl, fontsize=8); ax.invert_yaxis()
ax.set_xlabel("Interaction R(I), percentage points (95% CI)"); ax.set_title("Universal Decomposition: interaction parts"); fig.tight_layout(); fig.savefig(os.path.join(C, "ud_interactions.png"), dpi=130); plt.close()
fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for nm, X, col in (("BASE", A["BASE"], "#4f81bd"), ("FRONTIER", A["FRONTIER"], "#c0504d"), ("NEUTRAL", Nn, "#7f7f7f")):
    s = np.sort(np.concatenate([np.asarray(v, float) for v in X.les_mass.values]))
    if len(s): ax[0].loglog(s, 1 - np.arange(len(s)) / len(s), label=nm, color=col)
    f = np.fft.rfftfreq(120)[1:]; Sp = []
    for a in X.act.values:
        a = np.asarray(a, float)
        if a.std() == 0: continue
        a = a - np.polyval(np.polyfit(np.arange(120), a, 1), np.arange(120)); p = np.abs(np.fft.rfft(a)) ** 2; Sp.append(p[1:] / p[1:].sum())
    ax[1].loglog(f, np.mean(Sp, 0), label=nm, color=col)
ss = np.logspace(0, 3, 20); ax[0].loglog(ss, 1 / ss, "k--", label="1/s reference"); ax[0].set_xlabel("lesion size (mass units)"); ax[0].set_ylabel("fraction of lesions >= size"); ax[0].legend()
ax[1].loglog(f, 0.02 * f[0] / f, "k--", label="1/f reference"); ax[1].set_xlabel("frequency (1/month)"); ax[1].set_ylabel("normalized power"); ax[1].legend(); ax[1].set_title("Monthly active-cell census spectrum")
fig.tight_layout(); fig.savefig(os.path.join(C, "neutral_baseline.png"), dpi=130); plt.close()
print(json.dumps(dict(pf=pf, recon=res["recon_fail_total"]), default=str))
