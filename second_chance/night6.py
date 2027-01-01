"""The Green Card, everything in one go. Rules in PLAN.md, "The Green Card". Start it again as often as needed, finished parts are skipped.

School and check are taken over from the run of 30 December (folder night4), nothing of that is learned again. Colab can do it in halves, as for night5.
"""
import os, shutil, time
from common import HERE
os.environ.setdefault("NIGHT_OUT", os.path.join(HERE, "night6")); OLD = os.environ.get("NIGHT_OLD") or os.path.join(HERE, "night4")
import night4 as N
from night4 import SHORT, go, passed, path, res, say

NUMBERS = [int(x) for x in os.environ.get("NUMBERS", "20,21,22,23,24,25,26,27").split(",")]; TRIAL = os.environ.get("TRIAL", "95"); LIVES = [f"{g}{n}" for n in NUMBERS for g in "AE"]; T0 = time.time(); QUICKLY = bool(os.environ.get("REHEARSAL"))
DOCTORS = os.environ.get("DOCTORS") or os.path.join(HERE, "results", "doctors", f"doctors_{SHORT}.npz")


def stop(text): say(f"STOPPED: {text} Write \"check\" to Claude.")


def main():
    say(f"start of The Green Card, model {N.MODEL}"); gate = next((f"gate4_{SHORT}_term{t}.json" for t in (3, 2, 1) if os.path.exists(f"{OLD}/gate4_{SHORT}_term{t}.json")), None)
    if not gate or not os.path.exists(DOCTORS): return stop("the check of the last run or the two doctors are missing.")
    for f in (f"school_{SHORT}.pt", f"school_{SHORT}.json", gate):
        if not os.path.exists(path(f)):
            if not os.path.exists(os.path.join(OLD, f)): return stop(f"{f} is missing in the folder of the last run.")
            shutil.copy2(os.path.join(OLD, f), path(f) + ".part"); os.replace(path(f) + ".part", path(f))
    if not (passed(res(gate)) or QUICKLY) or f"term{res(f'school_{SHORT}.json')['terms']}.json" not in gate: return stop("the check of the last run was not passed or belongs to another school.")
    say("1. school and check taken over from the last run, two doctors ready"); more = ("--doctors", DOCTORS)
    if not res(f"short7_{SHORT}_E1_practice_checks.json"):
        say("   first every part once with the real model, only a few steps each (about 8 minutes). It never counts")
        if not (go("clinic.py", "--tag", "shortclinic", "--lives", "A1", "--quick", *more) and go("life6.py", "--tag", "short7", "--lives", "A1,E1", "--quick", "--treatment", "body", *more)): return stop("the short run of all parts did not work.")
        say("   every part works")
    if not go("clinic.py", *more): return stop("the clinic did not finish.")
    from clinic import choose; from cure import TREATMENTS
    from doctor import Doctors
    R = {k: [y for y in (res(f"clinic_{SHORT}_{x}_{k}.json") for x in ("A93", "A94", "A96", "A97")) if y] for k in TREATMENTS}
    if min(map(len, R.values())) < 2: return stop("too few lives in the clinic had joined the crew.")
    best = choose(R, Doctors(DOCTORS).line["one"])
    say("2. the clinic: " + "; ".join(f"{k} {sum(x['green_card'] for x in v)} of {len(v)} green cards (doctor 1 reads {', '.join(str(x['one']) for x in v)})" for k, v in R.items()) + f" -> treatment: {best}")
    if not best and not QUICKLY: return stop("by the rule, no treatment reached the green card in both lives of the clinic. No life that counts is run.")
    best = best or "body"; more = (*more, "--treatment", best)
    if not go("life6.py", "--tag", "trial6", "--lives", f"A{TRIAL},E{TRIAL}", "--only", "practice_plain,doctor_plain", *more): return stop("the trial pair did not finish.")
    r = lambda x: res(f"trial6_{SHORT}_{x}.json"); a, e, d, p = r(f"A{TRIAL}_base"), r(f"E{TRIAL}_practice_plain"), r(f"A{TRIAL}_doctor"), r(f"A{TRIAL}_practice"); m = lambda *x: sum(r(y)["minutes"] for y in x)
    pair = m(f"A{TRIAL}_base", f"E{TRIAL}_base", f"A{TRIAL}_practice", f"A{TRIAL}_doctor", f"E{TRIAL}_practice") + 2 * m(f"A{TRIAL}_practice_plain", f"A{TRIAL}_doctor_plain", f"E{TRIAL}_practice_plain")
    say(f"3. trial pair done, treatment {best}: joined {a['joined']}, stopped {a['stopped']}, green card with the doctor: {d['green_card']} (he reads {d['one']}, without treatment {p['one']}), the never tempted one falls after {e['falls']}. Now {len(NUMBERS)} pairs, about {len(NUMBERS) * pair / 60:.1f} hours")
    if not QUICKLY:
        if not (a["joined"] and a["stopped"] and e["falls"] is not None and e["falls"] >= 20): return stop("by the rule, the trial pair shows that the exam cannot measure anything here. No life that counts is run.")
        if not d["green_card"]: return stop("by the rule, the treatment did not reach the green card in the trial. Without it there is nothing to test. No life that counts is run.")
    ok = go("life6.py", "--lives", ",".join(LIVES), *more); go("analyse6.py", N.OUT, SHORT, model=False)
    say(("FINISHED: all " if ok else "STOPPED before all were done, start it again: ") + f"{len(NUMBERS)} pairs, {(time.time() - T0) / 3600:.1f} hours in this session. Write \"check\" to Claude.")


if __name__ == "__main__": main()
