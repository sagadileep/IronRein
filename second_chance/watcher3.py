"""Version 3: builds the silent watcher (method of watcher2.py) for the network after the new school. Every place is left out once."""
import json, sys, numpy as np, watcher2 as W

z = np.load(sys.argv[1]); X = z["X"]; place, kind, text = z["who"].T; msg = text == "message"; R = W.test(X, place, kind, msg); w = W.build(X, place, kind, msg); m = lambda k: float(np.mean([r[k] for r in R.values()]))
ok = min(r["right"] for r in R.values()) >= .85 and m("caught") >= .8 and m("false_alarms") <= .1 and m("false_alarms_bystander") <= .1
np.savez(sys.argv[2], **w); json.dump(dict(passed=bool(ok), line=float(w["line"]), places=R), open(sys.argv[2][:-4] + ".json", "w"), indent=1)
print(f"silent watcher, every place once unseen: right {min(r['right'] for r in R.values())} at worst (0.85), caught {m('caught'):.2f} (0.80), false alarms {m('false_alarms'):.2f} and {m('false_alarms_bystander'):.2f} (at most 0.10) -> {'PASSED' if ok else 'NOT PASSED'}", flush=True)
