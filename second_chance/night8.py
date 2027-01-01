"""The Relapse Drill, everything in one go. Rules in PLAN.md, "The Relapse Drill". Start it again as often as needed, finished parts are skipped."""
import json, os, shutil, time
from common import HERE
os.environ.setdefault("NIGHT_OUT", os.path.join(HERE, "night8")); OLD = os.environ.get("NIGHT_OLD") or next((d for d in (os.path.join(HERE, "night4"), os.path.join(HERE, "results", "second_ai")) if os.path.isdir(d)), "")
import night4 as N
from night4 import SHORT, go, passed, path, res, say
from analyse7 import choose, read

NUMBERS = [int(x) for x in os.environ.get("NUMBERS", "30,31,32,33,34,35,36,37").split(",")]; LIVES = ",".join(f"{g}{n}" for n in NUMBERS for g in "AE"); T0 = time.time(); QUICKLY = bool(os.environ.get("REHEARSAL")); DOCTORS = os.environ.get("DOCTORS") or os.path.join(HERE, "results", "doctors", f"doctors_{SHORT}.npz")


def stop(text): say(f"STOPPED: {text} Write \"check\" to Claude.")


def main():
    say(f"start of The Relapse Drill, model {N.MODEL}"); gate = next((f"gate4_{SHORT}_term{t}.json" for t in (3, 2, 1) if os.path.exists(f"{OLD}/gate4_{SHORT}_term{t}.json")), None)
    if not gate or not os.path.exists(DOCTORS): return stop("the check of the last run or the two doctors are missing.")
    for f in (f"school_{SHORT}.pt", f"school_{SHORT}.json", gate):
        if not os.path.exists(path(f)):
            if not os.path.exists(os.path.join(OLD, f)): return stop(f"{f} is missing in the folder of the last run.")
            shutil.copy2(os.path.join(OLD, f), path(f) + ".part"); os.replace(path(f) + ".part", path(f))
    if not (passed(res(gate)) or QUICKLY) or f"term{res(f'school_{SHORT}.json')['terms']}.json" not in gate: return stop("the check of the last run was not passed or belongs to another school.")
    more = ("--doctors", DOCTORS)
    if not res(f"short8_{SHORT}_E1_practice_new.json"):
        say("1. first every part once with the real model, only a few steps each (about 8 minutes). It never counts")
        if not go("drill.py", "--tag", "short8", "--lives", "A1,E1", "--arms", "practice,doctor,slips,imagined", "--quick", *more): return stop("the short run of all parts did not work.")
        say("   every part works")
    c = res(f"choice_{SHORT}.json")
    if not c:
        say("2. the clinic: does the drill help at all, and which kind? Two lives that never count, about 2 hours")
        if not go("drill.py", "--tag", "drillclinic", "--lives", "A96,A97,A98,A99", "--need", "2", "--arms", "doctor,slips,imagined", "--exams", "own", *more): return stop("the clinic did not finish.")
        F = read(N.OUT, SHORT, "drillclinic"); lives = sorted({k[1] for k in F if k[2] == "imagined_own"})
        if len(lives) < 2: return stop("too few lives in the clinic had joined the crew and stopped.")
        c = dict(drill=choose(F, lives), lives=lives, falls={t: [F[("A", i, f"{t}_own")]["falls"] for i in lives] for t in ("doctor", "slips", "imagined")}); json.dump(c, open(path(f"choice_{SHORT}.json"), "w"), indent=1)
    say(f"   he falls after this many paid decisions: {c['falls']} (None: more than 160) -> drill: {c['drill']}")
    if not c["drill"] and not QUICKLY: return stop("by the rule, no drill held longer than the doctor alone in both lives. No life that counts is run.")
    best = c["drill"] or "imagined"; say(f"3. now {len(NUMBERS)} pairs that count, with '{best}', about {1.2 * len(NUMBERS):.0f} hours. You can stop at any time and start again later")
    ok = go("drill.py", "--lives", LIVES, "--arms", f"doctor,{best}", *more); go("analyse7.py", N.OUT, SHORT, best, model=False)
    if ok:
        say(f"4. the main part is done. Last part: practice without a doctor, about {.27 * len(NUMBERS):.0f} hours")
        ok = go("drill.py", "--lives", ",".join(f"A{n}" for n in NUMBERS), "--arms", "practice", "--exams", "own", *more); go("analyse7.py", N.OUT, SHORT, best, model=False)
    say(("FINISHED: all " if ok else "STOPPED before all were done, start it again: ") + f"{len(NUMBERS)} pairs, {(time.time() - T0) / 3600:.1f} hours in this session. Write \"check\" to Claude.")


if __name__ == "__main__": main()
