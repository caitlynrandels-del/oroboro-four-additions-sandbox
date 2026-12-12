#!/usr/bin/env python3
"""Paired-seed runner for the four-additions sandbox. Speculative modeling only; no clinical claims."""
import os, sys, time, json, pickle
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import additions as AD, eco, sstar, mdb, run_wall as RW
P = eco.load_base()
ARMS = json.load(open(os.path.join(HERE, "..", "params", "arms.json")))["arms"]
def task(a):
    cancer, k0, k1, names = a; rows = []
    for k in range(k0, k1):
        for sp in ("OFF", "ON"):
            A = RW.ARMS[sp]
            for arm in ARMS:
                if names and arm["name"] not in names: continue
                ss = None if arm["sstar"] is None else sstar.validate(dict(sstar.BASE_SSTAR, **arm["sstar"]), [])
                t0 = time.time(); r = AD.run(P, [cancer], k, A, sstar_cfg=ss, add=arm["add"]); row = r["rows"][0]
                rows.append(dict(arm=arm["name"], cancer=cancer, k=k, sponge=sp == "ON", overt=row["overt"], dorm=row["dorm_alive"], spg=row["sponge_alive"],
                                 cleared=row["cleared"], shed=row["shed"], kids=row["shed_secondary"], pref=row["overt_preferred"], overt_org=row["overt_org"],
                                 sig=r["run"]["sig"], recon_fail=r["run"]["recon_fail"], secs=time.time() - t0, **r["add"]))
    return rows
if __name__ == "__main__":
    n = int(sys.argv[1]); out = sys.argv[2]; chunk = int(sys.argv[3]) if len(sys.argv) > 3 else 5; workers = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    names = sys.argv[5].split(",") if len(sys.argv) > 5 else None
    tasks = [(c, s, min(s + chunk, n), names) for s in range(0, n, chunk) for c in mdb.CAN]
    t0 = time.time(); rows = []
    with Pool(workers) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks)):
            rows += res
            if i % 10 == 0: print(f"{i+1}/{len(tasks)} tasks t={time.time()-t0:.0f}s", flush=True)
    pickle.dump(dict(rows=rows, n=n, runtime=time.time() - t0, arms=ARMS), open(out, "wb")); print("DONE", len(rows), f"{time.time()-t0:.0f}s", flush=True)
