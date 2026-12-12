#!/usr/bin/env python3
"""1/f NEUTRAL baseline for the four-additions sandbox. Speculative modeling only; no clinical claims.
Same paired seeds, same 120-month horizon, same per-tank shed schedule (reconstructed exactly from the engine RNG), same 7-organ
24^3 geometry. Cells are EXCHANGEABLE: every monthly transition is a constant probability equal to the BASE arm's pooled
per-(cancer, sponge) rate (flow counts / cell-months at risk) from the same run, so the null matches BASE marginals by construction.
Neutral organ choice: blood-flow uptake share (BIO.UPT_SHARE, ICRP 89) among the cancer's organs - anatomy only, no seed-soil.
Lesions grow by neutral stochastic logistic drift: births Poisson(g m), deaths Poisson(g m^2/K) (inherited g=mass_growth, K=mass_K
defaults), lesion kept at >=1 cell (overt lesions persist as in the engine). Reseeding: constant per-lesion rate matched to BASE.
"""
import os, sys, math, pickle
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import additions as AD, eco, mdb, run_wall as RW, bio as BIO
from eco import CIRC, DORM, OVERT, CLEARED, LOST, SPONGE, NS, NO, OI
P = eco.load_base()
def sched_for(cancer, k, sp):
    A = RW.ARMS[sp]; seed0 = mdb.SEEDS[cancer] * 1000 + k
    rs_p = eco.rng_run(seed0, 7 + 1000 + (0 if not A.get("vary") else 1)); R, _ = eco.build_run_params(P, [cancer], k, A, rs_p)
    sd = R["lineages"][cancer]["seed"]; g = mdb.frailty(sd, R.get("frailty_k"))
    return eco.shed_counts(sd, R["months"], P["shed_rate"] * g * R["shed_mult"])
def rates(base_rows):
    F = sum(r["flow"] for r in base_rows).astype(float); E = sum(r["expo"] for r in base_rows).astype(float)
    Pm = np.zeros((NS, NS))
    for s in range(NS):
        if E[s] > 0: Pm[s] = F[s] / E[s]
        Pm[s, s] = max(0.0, 1 - Pm[s].sum() + Pm[s, s])
    ov_expo = E[OVERT]; kid = sum(r["kids"] for r in base_rows)   # engine 'shed_secondary'
    return Pm, (kid / ov_expo if ov_expo > 0 else 0.0)
def sim(cancer, k, sp, Pm, kid_rate, g=0.15, K=20.0):
    rng = np.random.default_rng([mdb.SEEDS[cancer], k, 1 if sp == "ON" else 0, 777]); sch = sched_for(cancer, k, sp)
    orgs = [OI[o] for o in mdb.ORGANS[cancer]]; w = BIO.UPT_SHARE[orgs]; w = w / w.sum()
    st = []; org = []; din = []; dout = []; mass = []; act = np.zeros(120, np.int16); col = np.zeros(120, np.int16); colo = np.zeros(NO, np.int32)
    st = np.zeros(0, np.int8); org = np.full(0, -1, np.int8); din = np.zeros(0, np.int16) - 1; dout = np.zeros(0, np.int16) - 1; mass = np.zeros(0)
    for t in range(120):
        m = t + 1; nn = sch[t]
        nk = rng.poisson(kid_rate * (st == OVERT).sum()) if len(st) else 0
        add = nn + nk
        if add:
            st = np.concatenate([st, np.full(add, CIRC, np.int8)]); org = np.concatenate([org, np.full(add, -1, np.int8)])
            din = np.concatenate([din, np.full(add, -1, np.int16)]); dout = np.concatenate([dout, np.full(add, -1, np.int16)]); mass = np.concatenate([mass, np.zeros(add)])
        new = st.copy()
        for s in (CIRC, DORM, SPONGE):
            ix = np.nonzero(st == s)[0]
            if len(ix): new[ix] = rng.choice(NS, size=len(ix), p=Pm[s] / Pm[s].sum())
        # organ for newly dormant (from circ) ; sponge->dorm keeps a flow-share organ
        nd = (new == DORM) & (org < 0)
        if nd.any(): org[nd] = np.array(orgs)[rng.choice(len(orgs), size=int(nd.sum()), p=w)]
        nc = (new == OVERT) & (st != OVERT)
        if nc.any():
            mass[nc] = 1.0; col[t] = int(nc.sum()); np.add.at(colo, org[nc].astype(int), 1)
        ov = np.nonzero((st == OVERT))[0]
        if len(ov):
            b = rng.poisson(g * mass[ov]); d = rng.poisson(g * mass[ov] ** 2 / K); mass[ov] = np.maximum(1.0, mass[ov] + b - d)
        e = (new == DORM) & (din < 0); din[e] = m
        lv = (st == DORM) & (new != DORM) & (dout < 0); dout[lv] = m
        st = new; act[t] = int(((st == CIRC) | (st == DORM)).sum())
    ep = din >= 0
    return dict(overt=int((st == OVERT).sum()), dorm=int((st == DORM).sum()), spg=int((st == SPONGE).sum()), cleared=int((st == CLEARED).sum()),
                les_mass=mass[st == OVERT].astype(np.float32), dur=(np.where(dout[ep] >= 0, dout[ep], 121) - din[ep]).astype(np.int16), cens=dout[ep] < 0,
                act=act, col=col, colo_o=colo)
