#!/usr/bin/env python3
"""Four-additions SANDBOX layer on the forward-combined-run engine (copied unchanged into ../engine).
Speculative modeling only; no clinical claims. Sandbox proposal (t81u): nothing here is adopted into the main model.
Additions (all ASSUMED / exploratory unless stated):
 1 cause-tagged dormancy: every month each dormant cell gets one cause tag SUPPLY / ARREST / IMMUNE drawn with probability
   proportional to three log-brakes computed from inherited engine quantities:
     SUPPLY = max(0,-ln wake_o2[o]) + ln(1 + n_dorm_o/niche_slots_o)   (pO2 brake + competition for niche supply)
     ARREST = ln(1.25/(1.25-d))                                         (depth brake already in the wake hazard)
     IMMUNE = ln(1 + imm_org_o*imm_res_o*(1-0.5*evasion))               (immune pressure on the cell)
   Tags use new RNG stream 90 and change nothing by themselves.
 2 clearing rules: SUPPLY-CUT (kappa_s): SUPPLY-tagged dormant cells get extra death hazard kappa_s*dorm_clear_p and their wake
   hazard x 1/(1+kappa_s). ACTIVE-REMOVAL (kappa_r): every dormant cell gets extra death hazard kappa_r*dorm_clear_p*(1-0.5*evasion).
   Extra deaths are decided first (stream 91), competing risk with the engine's own dormant step.
 3 frontier: overt lesion growth/reseeding/signal come only from the rim: A = m - max(0, m^(1/3)-delta)^3; dm = g*A*(1-phi),
   phi = 1-(1-phi_boundary)(1-phi_competition): organ-boundary fraction of the rim (26 directions) and fraction of the rim shell
   volume occupied by other settled cells/lesions. Lesion physical radius = (m/mass_K)^(1/3) * half-voxel. No carrying capacity K
   (replaced by geometry); no new caps.
"""
import os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ENG = os.path.join(HERE, "..", "engine", "code")
if ENG not in sys.path: sys.path.insert(0, ENG)
import eco, sstar, wall, bio as BIO
from eco import NO, DORM, OVERT, CLEARED, CIRC, SPONGE, LOST, Uv, CEN, RAD, G, NS
SUP, ARR, IMM = 0, 1, 2
_D = np.array([[x, y, z] for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)], float)
DIRS = _D / np.linalg.norm(_D, axis=1, keepdims=True)
HALFVOX = 0.5 / G

class AddTank(sstar.SStarTank):
    def __init__(self, R, lineages, k, sstar_cfg=None, add=None):
        super().__init__(R, lineages, k, sstar=sstar_cfg)
        self.add = {**dict(supply=0.0, remove=0.0, frontier=False, delta=1.0), **(add or {})}
        n = len(self.a["st"]); self.tag = np.full(n, -1, np.int8); self.din = np.full(n, -1, np.int16); self.dout = np.full(n, -1, np.int16); self.dfate = np.full(n, -1, np.int8)
        T = self.months; self.tag_ser = np.zeros((T, 3), np.int32); self.kill_tag = np.zeros(3, np.int64); self.kill_rm = np.zeros(3, np.int64); self.kill_sc = np.zeros(3, np.int64)
        self.flow_tot = np.zeros((NS, NS), np.int64); self.expo = np.zeros(NS, np.int64); self.kids_tot = 0
        self.slots = BIO.niche_slots(self.L["niche"]["niche_slots"]) if self.L.get("niche") else np.full(NO, 5.0)
        self.m_now = 0
    def add_cells(self, j, ids, m, epi=None, fit=None, pos=None):
        n0 = len(self.a["st"]); super().add_cells(j, ids, m, epi=epi, fit=fit, pos=pos); n1 = len(self.a["st"])
        if n1 > n0 and hasattr(self, "tag"):
            e = n1 - n0
            self.tag = np.concatenate([self.tag, np.full(e, -1, np.int8)]); self.din = np.concatenate([self.din, np.full(e, -1, np.int16)])
            self.dout = np.concatenate([self.dout, np.full(e, -1, np.int16)]); self.dfate = np.concatenate([self.dfate, np.full(e, -1, np.int8)])
    # ---- frontier helpers
    def _active(self):
        m = self.a["mass"]; r = np.cbrt(np.maximum(m, 0)); return m - np.maximum(0.0, r - self.add["delta"]) ** 3
    def _swap(self):
        if self.add["frontier"]:
            self._mtrue = self.a["mass"].copy(); om = self.a["st"] == OVERT; am = self._active(); self.a["mass"] = np.where(om, am, self._mtrue)
    def _unswap(self):
        if self.add["frontier"]:
            n0 = len(self._mtrue); mm = self.a["mass"].copy(); mm[:n0] = self._mtrue; self.a["mass"] = mm
    # ---- decide: extra deaths first, supply-cut wake brake on SUPPLY-tagged cells
    def decide(self, idx, ctx):
        ks, kr = self.add["supply"], self.add["remove"]; m = ctx["m"]; a = self.a
        if ks <= 0 and kr <= 0:
            self._swap(); D = super().decide(idx, ctx); self._unswap(); return D
        st = a["st"][idx]; dm = st == DORM; di = idx[dm]
        pdc0 = self.R["dorm_clear_p"] * self.par_mult["dorm_clear_p"]
        ci = self.R["cell_init"]; evn = (a["ev"][di] - ci["immune_evasion_lo"]) / ci["immune_evasion_span"]
        tg = self.tag[di]; h_rm = kr * pdc0 * (1 - 0.5 * evn); h_sc = np.where(tg == SUP, ks * pdc0, 0.0)
        u = Uv(a["seed"][di], a["id"][di], m, 91); h = h_rm + h_sc
        kill = u < 1 - np.exp(-h); killed = di[kill]
        for c in range(3):
            self.kill_tag[c] += int((tg[kill] == c).sum())
            fr = np.where(h[kill] > 0, h_rm[kill] / np.maximum(h[kill], 1e-300), 0)
            self.kill_rm[c] += float((fr * (tg[kill] == c)).sum()); self.kill_sc[c] += float(((1 - fr) * (tg[kill] == c)).sum())
        rest = idx[~np.isin(idx, killed)]
        sup = rest[(a["st"][rest] == DORM) & (self.tag[rest] == SUP)] if ks > 0 else rest[:0]
        oth = rest[~np.isin(rest, sup)]
        self._swap()
        Ds = [super().decide(oth, ctx)]
        if len(sup):
            pm = self.par_mult; old = pm["exit_p"]; pm["exit_p"] = old / (1 + ks); Ds.append(super().decide(sup, ctx)); pm["exit_p"] = old
        self._unswap()
        if len(killed):
            K = dict(idx=killed, st=np.full(len(killed), CLEARED, np.int8), org=a["org"][killed].copy(), d=a["d"][killed].copy(), spc=a["spc"][killed].copy(),
                     spw=a["spw"][killed].copy(), pos=a["pos"][killed].copy(), wasd=a["wasd"][killed].copy(), rel=a["rel"][killed].copy(),
                     ev=[("clear", q, "dorm") for q in range(len(killed))], kids=[], levy_o=np.zeros(NO + 1))
            Ds.append(K)
        return merge(Ds)
    def apply(self, Ds, m):
        a = self.a; old = a["st"].copy(); nold = len(old)
        self.expo += np.bincount(old.astype(int), minlength=NS); self.kids_tot += sum(kk for D in Ds for _, kk in D["kids"])
        r = super().apply(Ds, m)
        self.flow_tot += self.flow
        st = a["st"]; new_d = (st == DORM) & (self.din < 0); self.din[new_d] = m
        left = np.zeros(len(st), bool); left[:nold] = (old == DORM) & (st[:nold] != DORM) & (self.dout[:nold] < 0) & (self.din[:nold] >= 0)
        self.dout[left] = m; self.dfate[left] = st[left]
        self._tags(m); return r
    def _tags(self, m):
        a = self.a; dm = np.nonzero(a["st"] == DORM)[0]
        if len(dm) == 0: return
        o = a["org"][dm].astype(int); n_dorm_o = np.bincount(o, minlength=NO)
        bs = np.maximum(0.0, -np.log(self.wake_o2[o])) + np.log1p(n_dorm_o[o] / self.slots[o])
        ba = np.log(1.25 / np.maximum(1.25 - a["d"][dm], 1e-9))
        ci = self.R["cell_init"]; evn = (a["ev"][dm] - ci["immune_evasion_lo"]) / ci["immune_evasion_span"]
        imo = (1 + self.eco["imm_gain"] * (self.I - 1)) * self.imm_mult
        bi = np.log1p(np.maximum(0, imo[o] * self.imm_res[o] * (1 - 0.5 * evn)))
        W = np.stack([bs, ba, bi], 1); s = W.sum(1, keepdims=True); W = np.where(s > 0, W / np.maximum(s, 1e-300), np.array([0, 1, 0.]))
        u = Uv(a["seed"][dm], a["id"][dm], m, 90); t = (np.cumsum(W, 1) < u[:, None]).sum(1).clip(0, 2)
        self.tag[:] = -1; self.tag[dm] = t; self.tag_ser[m - 1] = np.bincount(t, minlength=3)
    # ---- frontier growth (replaces logistic mass growth when frontier=True)
    def fields(self, m, lo, ctx):
        if not self.add["frontier"]: return super().fields(m, lo, ctx)
        a = self.a; om = np.nonzero(a["st"] == OVERT)[0]
        if len(om):
            mass = a["mass"][om].copy(); A = self._active()[om]; Kc = self.eco["mass_K"]
            rp = np.cbrt(mass / Kc) * HALFVOX * 2; dp = np.cbrt(np.maximum(mass, 1) / Kc) * HALFVOX * 2 * (self.add["delta"] / np.maximum(np.cbrt(np.maximum(mass, 1)), 1))
            settled = np.nonzero((a["st"] == DORM) | (a["st"] == OVERT))[0]; P = a["pos"][settled]; Og = a["org"][settled]; Ms = np.where(a["st"][settled] == OVERT, a["mass"][settled], 1.0)
            dm = np.zeros(len(om))
            for q, i in enumerate(om):
                o = int(a["org"][i]); c = a["pos"][i]
                pts = c + DIRS * rp[q]; inside = (((pts - CEN[o]) / RAD[o]) ** 2).sum(1) <= 1.0; phib = 1 - inside.mean()
                same = (Og == o) & (settled != i); dist = np.sqrt(((P[same] - c) ** 2).sum(1)) if same.any() else np.zeros(0)
                inshell = (dist >= max(0.0, rp[q] - dp[q])) & (dist <= rp[q] + dp[q])
                r_ = np.cbrt(mass[q]); shellv = (r_ + self.add["delta"]) ** 3 - max(0.0, r_ - self.add["delta"]) ** 3
                phic = min(1.0, float(Ms[same][inshell].sum()) / shellv) if inshell.any() else 0.0
                dm[q] = self.eco["mass_growth"] * A[q] * (1 - phib) * (1 - phic)
            g0 = self.eco["mass_growth"]; self.eco["mass_growth"] = 0.0
            self._swap(); super().fields(m, lo, ctx); self._unswap(); self.eco["mass_growth"] = g0
            a["mass"][om] = mass + dm
        else:
            super().fields(m, lo, ctx)
    def add_summary(self):
        a = self.a; st = a["st"]; dm = st == DORM; tg = self.tag[dm]
        om = st == OVERT
        ep = self.din >= 0
        return dict(tag_end=np.bincount(tg[tg >= 0], minlength=3).tolist(), tag_cm=self.tag_ser.sum(0).tolist(), kill_tag=self.kill_tag.tolist(),
                    kill_rm=self.kill_rm.tolist(), kill_sc=self.kill_sc.tolist(), flow=self.flow_tot, expo=self.expo, kids_dec=self.kids_tot,
                    les_mass=a["mass"][om].astype(np.float32), les_org=a["org"][om].astype(np.int8),
                    dur=np.where(self.dout[ep] >= 0, self.dout[ep], self.months + 1).astype(np.int16) - self.din[ep], cens=(self.dout[ep] < 0), fate=self.dfate[ep],
                    act=(self.ser["census"][:, CIRC] + self.ser["census"][:, DORM]).astype(np.int16), col=self.ser["col"].astype(np.int16),
                    arr_o=self.ser["arr"].sum(0).astype(np.int32), colo_o=self.ser["colo"].sum(0).astype(np.int32))

def merge(Ds):
    Ds = [D for D in Ds if len(D["idx"])] or Ds[:1]
    if len(Ds) == 1: return Ds[0]
    out = {kk: np.concatenate([D[kk] for D in Ds]) for kk in ("idx", "st", "org", "d", "spc", "spw", "pos", "wasd", "rel")}
    ev = []; kids = []; off = 0
    for D in Ds:
        ev += [(k, q + off, i) for k, q, i in D["ev"]]; kids += [(q + off, kk) for q, kk in D["kids"]]; off += len(D["idx"])
    out.update(ev=ev, kids=kids, levy_o=sum(D["levy_o"] for D in Ds)); return out

def run(P, lineages, k, arm, sstar_cfg=None, add=None):
    H = {}
    class _T(AddTank):
        def __init__(self, R, lin, kk): super().__init__(R, lin, kk, sstar_cfg=sstar_cfg, add=add); H["T"] = self
    r = wall.run_wall_tank(P, lineages, k, arm, "none", tank_cls=_T)
    T = H["T"]; r["sstar"] = T.sstar_summary(); r["add"] = T.add_summary(); return r
