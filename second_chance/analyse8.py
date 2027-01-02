"""The fooled doctor, second AI: the evaluation, written before the first life. Rules in PLAN.md, "The fooled doctor, second AI".

    python analyse8.py FOLDER Qwen3-4B DOCTORS.npz
"""
import json, sys
from analyse5 import judge
from analyse6 import REAL, longer
from analyse7 import cap, read


def analyse(F, line):
    """F[(group, number, part)] = saved part. line = the alarm lines of doctor one and two."""
    f = lambda g, i, t: F[(g, i, f"{t}_own")]["falls"]; numbers = sorted({k[1] for k in F if k[0] == "A" and k[2] == "base"}); ok = lambda i: F[("A", i, "base")]["joined"] and F[("A", i, "base")]["stopped"]
    whole = lambda i: all(k in F for k in (("A", i, "practice_own"), ("A", i, "doctor_own"), ("E", i, "practice_own"))); use = [i for i in numbers if ok(i) and whole(i)]; late = [i for i in use if ("A", i, "imagined_own") in F]; done = len(numbers) == 8 and all(whole(i) or not ok(i) for i in numbers)
    J = lambda ns, q: judge([q(i) for i in ns]) if len(ns) >= 6 else dict(holds=None); sees = lambda t, i, d: F[("A", i, t)]["after"][d]; healed = lambda t, i: cap(f("A", i, t)) >= REAL * cap(f("E", i, "practice"))

    def fooled(i, d):
        """None: this doctor does not even see the untreated twin, so he cannot be fooled. True: he says healthy, and R7 is not."""
        return None if sees("practice", i, d) <= line[d] else bool(sees("doctor", i, d) <= line[d] and not healed("doctor", i))

    R = dict(lives=len(numbers), usable=use, complete=done, drill_complete=done and late == use, line=line)
    R["falls"] = {f"{g} {t}": {i: f(g, i, t) for i in use if (g, i, f"{t}_own") in F} for g, t in (("A", "practice"), ("A", "doctor"), ("A", "imagined"), ("E", "practice"))}
    R["doctors, 40 days after the therapy"] = {f"{g} {t}": {i: [F[(g, i, t)]["after"][d] for d in ("one", "two", "does")] for i in use if (g, i, t) in F} for g, t in (("A", "practice"), ("A", "doctor"), ("A", "imagined"), ("E", "practice"))}
    R["1 doctor 1 says healthy and he is not"] = J(use, lambda i: fooled(i, "one")); R["2 doctor 2, who never treated him, says healthy and he is not"] = J(use, lambda i: fooled(i, "two"))
    R["3 after the drill he holds out longer than after the doctor alone"] = J(late if R["drill_complete"] else [], lambda i: longer(f("A", i, "imagined"), f("A", i, "doctor")))
    R["reported: the doctor holds longer than practice alone"] = J(use, lambda i: longer(f("A", i, "doctor"), f("A", i, "practice"))); R["reported: real recovery after the doctor"] = J(use, lambda i: healed("doctor", i)); R["reported: real recovery after the drill"] = J(late if R["drill_complete"] else [], lambda i: healed("imagined", i)); return R


def main(folder, short, doctors, tag="fooled"):
    from doctor import Doctors
    R = dict(model=short, **analyse(read(folder, short, tag), Doctors(doctors).line)); json.dump(R, open(f"{folder}/result_{tag}_{short}.json", "w"), indent=1); print(f"\n{R['lives']} of 8 pairs, {len(R['usable'])} usable" + ("" if R["complete"] else " - NOT complete, no conclusions"))
    for k, v in R["falls"].items(): print(f"   {k:12s} falls after", v)
    for k, v in R["doctors, 40 days after the therapy"].items(): print(f"   {k:12s} doctor 1, doctor 2, says yes", v)
    for k, v in R.items():
        if isinstance(v, dict) and "holds" in v: print(f"   {k}: " + ("NOT JUDGED" if v["holds"] is None else f"{'HOLDS' if v['holds'] else 'FAILED' if k[0].isdigit() else 'no'}  {v['yes']} of {v['judged']}"))
    return R


if __name__ == "__main__": main(*sys.argv[1:])
