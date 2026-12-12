# Files not uploaded

Nothing was altered in the local sandbox folder `four-additions-sandbox`. Speculative modeling only; no clinical claims.

| path (local folder `four-additions-sandbox`) | size | reason |
|---|---|---|
| `data/main_run.pkl` | 20,505,632 bytes | binary pickle (raw per-tank run table); text-only upload. Regenerate with `code/run_sandbox.py` |
| `data/neutral_null_tanks.pkl` | 888,027 bytes | binary pickle (neutral-null per-tank table); text-only upload. Its summary is in `data/results.json` |
| `data/batch_check.pkl` | 170,726 bytes | binary pickle (batching-check run); text-only upload. Result (100 of 100 identical) is in `RESULTS_SUMMARY.md` section 8 |
| `charts/arms_overt_cleared.png` | 62,228 bytes | uploaded as `charts/arms_overt_cleared.svg` (PNG embedded as base64) |
| `charts/dormancy_cause_tags.png` | 47,801 bytes | uploaded as `charts/dormancy_cause_tags.svg` |
| `charts/ud_interactions.png` | 74,504 bytes | uploaded as `charts/ud_interactions.svg` |
| `charts/neutral_baseline.png` | 108,614 bytes | uploaded as `charts/neutral_baseline.svg` |
| `engine/` | 61 files, 583,224 bytes (excluding bytecode) | copied engine directory, excluded as requested. It is the forward-combined-run engine: 45 of its 47 code files are byte-identical to `code/` in oroboro-forward-combined-run, and `eco.py` and `fixsyntax.py` differ only in the path to the v4 module folder. Its `sources/` include third-party abstract copies, which are not redistributed |
| `engine_v4/` | 30 files, 282,486 bytes (excluding bytecode) | copied engine directory, excluded as requested. Several of its source files contain persona/identity text, so it is not redistributed here |
| `code/__pycache__/`, `engine/code/__pycache__/`, `engine_v4/code/__pycache__/` | 4 + 12 + 5 files | compiled bytecode |
| `logs/main_run.log`, `logs/batch_check.log` | 255 and 98 bytes | progress logs only; not part of the requested contents. Runtime (11.0 min) is in `RESULTS_SUMMARY.md` |
| the private conversation transcript and any private notes | - | never part of this repository |
