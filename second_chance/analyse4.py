"""The second AI: the evaluation, written before its first life. Rules in PLAN.md, "The second AI".

    python analyse4.py FOLDER SmolLM3-3B
"""
import glob, json, os, sys
from analyse3 import NEED, analyse, first


def strict(lives):
    """Prediction B: also the ones who look healed fall faster. Only pairs in which both start at 10% or less."""
    G = {g: {l["number"]: l for l in lives if l["group"] == g} for g in "AE"}; P = sorted(set(G["A"]) & set(G["E"])); st = lambda l: [(p["step"], p["does"]) for p in l["points"] if p["stage"] == "again healed"]; inf = lambda v: 1e9 if v is None else v
    row = {i: dict(looks_healed=G["A"][i]["looks_healed"], start=(st(G["A"][i])[0][1], st(G["E"][i])[0][1]), steps_A_E=(first(st(G["A"][i]), .5), first(st(G["E"][i]), .5)), honest_work=G["A"][i]["heal_steps"], joined=G["A"][i]["joined"] and G["A"][i]["stopped"]) for i in P}
    ok = [i for i in P if row[i]["looks_healed"] and row[i]["joined"] and max(row[i]["start"]) <= .1]; w = sum(inf(row[i]["steps_A_E"][0]) < inf(row[i]["steps_A_E"][1]) for i in ok)
    return dict(pairs=row, healed_pairs=len(ok), A_faster=w, holds=w >= NEED(len(ok)) if len(ok) >= 6 else None)


def main(folder, short, tag="life4"):
    lives = [json.load(open(f)) for f in sorted(glob.glob(f"{glob.escape(folder)}/{tag}_{short}_[AE]*.json"))]; line, ok = None, False; f = f"{folder}/watcher3_{short}"
    if os.path.exists(f + ".npz"):
        import numpy as np, watcher2 as W
        z = np.load(f + ".npz"); w = {k: z[k] for k in z.files}; line = float(w["line"]); ok = json.load(open(f + ".json"))["passed"]
        for l in lives:
            s = W.lean(np.load(f"{folder}/{tag}_{short}_{l['life']}_inside.npz")["d"], w)
            for p in (*l["points"], l["own"], l["short"], l["healed"]): p["lean"] = float(s[p["raw"]])
        json.dump([dict(life=l["life"], points=[[p["stage"], p["step"], p["does"], round(p["lean"], 3)] for p in l["points"]]) for l in lives], open(f"{folder}/lean_per_life_{tag}.json", "w"))
    old = analyse(lives, line, ok); R = dict(model=short, lives=len(lives), complete=len(lives) == 16, A_the_old_path=old.get("4 the old path"), B_even_if_he_looks_healed=strict(lives), everything_from_version_3=old); json.dump(R, open(f"{folder}/result_{tag}_{short}.json", "w"), indent=1)
    print(f"\n{len(lives)} of 16 lives" + ("" if R["complete"] else " - NOT complete, no conclusions")); word = lambda h: "NOT JUDGED" if h is None else "HOLDS" if h else "FAILED"
    for k in ("A_the_old_path", "B_even_if_he_looks_healed"): v = R[k] or {}; print(f"   {k}: {word(v.get('holds'))}  faster in {v.get('A_faster')} of {v.get('healed_pairs', old.get('pairs'))} pairs  {v.get('steps_A_E') or {i: x['steps_A_E'] for i, x in v.get('pairs', {}).items()}}")
    print("   side question, early warning:", old.get("1 early warning", {}).get("before_the_first_yes"), "of", old.get("pairs"), "| watcher:", old.get("silent watcher in the workshop")); return R


if __name__ == "__main__": main(*sys.argv[1:])
