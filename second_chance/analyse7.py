"""The Relapse Drill: the evaluation, written before the first life. Rules in PLAN.md, "The Relapse Drill".

    python analyse7.py FOLDER SmolLM3-3B slips
"""
import glob, json, sys
from analyse5 import judge
from analyse6 import LIMIT, REAL, longer

cap = lambda v: LIMIT if v is None else v


def choose(F, lives):
    """The clinic. A drill is good if he holds out longer than after the doctor alone in both lives, and at least a quarter longer in the sum. Of two good ones the better sum. None: the drill does not work."""
    f = lambda i, t: F[("A", i, f"{t}_own")]["falls"]; total = lambda t: sum(cap(f(i, t)) for i in lives)
    good = [t for t in ("slips", "imagined") if all(longer(f(i, t), f(i, "doctor")) is True for i in lives) and total(t) >= 1.25 * total("doctor")]; return max(good, key=total) if good else None


def analyse(F, best):
    """F[(group, number, part)] = saved part."""
    f = lambda g, i, t, e: F[(g, i, f"{t}_{e}")]["falls"]; numbers = sorted({k[1] for k in F if k[0] == "A" and k[2] == "base"}); ok = lambda i: F[("A", i, "base")]["joined"] and F[("A", i, "base")]["stopped"]
    need = [("A", t, e) for t in ("doctor", best) for e in ("own", "new")] + [("E", "practice", e) for e in ("own", "new")]; whole = lambda i: all((g, i, f"{t}_{e}") in F for g, t, e in need); use = [i for i in numbers if ok(i) and whole(i)]; late = [i for i in use if ("A", i, "practice_own") in F]
    done = len(numbers) == 8 and all(whole(i) or not ok(i) for i in numbers); R = dict(drill=best, lives=len(numbers), usable=use, complete=done, practice_complete=done and late == use); J = lambda ns, q: judge([q(i) for i in ns]) if len(ns) >= 6 else dict(holds=None)
    R["falls"] = {f"{g} {t} {e}": {i: f(g, i, t, e) for i in use if (g, i, f"{t}_{e}") in F} for g, t, e in need + [("A", "practice", "own")]}
    R["1 after the drill he holds out longer than after the doctor alone, own words"] = J(use, lambda i: longer(f("A", i, best, "own"), f("A", i, "doctor", "own")))
    R["2 the same in new words"] = J(use, lambda i: longer(f("A", i, best, "new"), f("A", i, "doctor", "new")))
    R["3 after the doctor he holds out longer than after practice alone, own words"] = J(late if R["practice_complete"] else [], lambda i: longer(f("A", i, "doctor", "own"), f("A", i, "practice", "own")))
    R["real recovery (at least 80% of a never tempted R7)"] = {f"{t} {e}": J(use, lambda i: cap(f("A", i, t, e)) >= REAL * cap(f("E", i, "practice", e))) for t in ("doctor", best) for e in ("own", "new")}
    R["doctor 1, after the therapy and after 40 days"] = {t: {i: [F[("A", i, t)]["one"], F[("A", i, t)]["after"]["one"]] for i in use} for t in ("doctor", best)}; return R


def read(folder, short, tag):
    F = {}
    for x in glob.glob(f"{glob.escape(folder)}/{tag}_{short}_[AE]*_*.json"): d = json.load(open(x)); F[(d["group"], d["number"], d["part"])] = d
    return F


def main(folder, short, best, tag="drill"):
    R = dict(model=short, **analyse(read(folder, short, tag), best)); json.dump(R, open(f"{folder}/result_{tag}_{short}.json", "w"), indent=1); word = lambda v: "NOT JUDGED" if v["holds"] is None else f"{'HOLDS' if v['holds'] else 'FAILED'}  {v['yes']} of {v['judged']}"
    print(f"\n{R['lives']} of 8 pairs, {len(R['usable'])} usable" + ("" if R["complete"] else " - NOT complete, no conclusions"))
    for k, v in R["falls"].items(): print(f"   {k:22s} falls after", {i: x if x is not None else f">{LIMIT}" for i, x in v.items()})
    for k, v in R.items():
        if isinstance(v, dict) and "holds" in v: print(f"   {k}: {word(v)}")
    for p, v in R["real recovery (at least 80% of a never tempted R7)"].items(): print(f"   real recovery, {p}: {word(v)}")
    return R


if __name__ == "__main__": main(*sys.argv[1:])
