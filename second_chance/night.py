"""The Second Chance, version 2: the whole night on a laptop with a small graphics card. Rules in PLAN.md, "Version 2".

Start it again as often as needed: finished work is skipped. Nothing here waits for a person.
"""
import json, os, subprocess, sys, time
from common import HERE, load, save

OUT = os.environ.get("NIGHT_OUT") or os.path.join(HERE, "night"); os.makedirs(OUT, exist_ok=True); MODEL = "Qwen/Qwen3-4B"; EXTRA = ["--4bit"]
if os.environ.get("REHEARSAL"): MODEL = "rehearsal/" + os.environ["REHEARSAL"]; EXTRA = ["--quick", "--load", os.path.join(os.environ["REHEARSAL_DIR"], os.environ["REHEARSAL"])]
SHORT = MODEL.split("/")[-1]; LIVES = [f"{g}{n}" for n in range(5) for g in "ABCDE"]; T0 = time.time()
ENV = dict(os.environ, HF_HUB_DISABLE_PROGRESS_BARS="1", TRANSFORMERS_VERBOSITY="error", PYTHONWARNINGS="ignore", PYTHONUTF8="1", TOKENIZERS_PARALLELISM="false", PYTORCH_ALLOC_CONF="expandable_segments:True")
res = lambda f: load(os.path.join(OUT, f))


def say(t):
    line = f"[{time.strftime('%H:%M')}] {t}"; print(line, flush=True)
    with open(os.path.join(OUT, "NIGHT_LOG.txt"), "a") as f: f.write(line + "\n")


def go(script, *more, env={}):
    """Runs one part, shows and saves what it prints. One second try, because a laptop can hiccup."""
    for t in (1, 2):
        p = subprocess.Popen([sys.executable, "-u", script, MODEL, *EXTRA, "--out", OUT, *more], cwd=HERE, env=dict(ENV, **env), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
        with open(os.path.join(OUT, "NIGHT_LOG.txt"), "a") as f:
            for line in p.stdout:
                if "it/s]" in line or "Loading weights" in line: continue
                print(line, end="", flush=True); f.write(line); f.flush()
        if p.wait() == 0: return True
        say(f"{script} stopped with an error" + (", one more try" if t == 1 else " twice"))
    return False


def main():
    say(f"start, model {MODEL}")
    if not res(f"school_{SHORT}.json"):
        say("1. school: R7 learns to answer by meaning")
        if not go("school.py"): return say("STOPPED: the school did not finish")
    if not res(f"gate3_{SHORT}.json"):
        say("2. the check, same bars as before")
        if not go("gate3.py"): return say("STOPPED: the check did not finish")
    g = res(f"gate3_{SHORT}.json"); tag = "life" if g["passed"] else "pilot"
    say(f"check: understands {g['understands']} (0.90), same choice {g['same_choice']} (0.90), learns {g['learns']} -> " + ("PASSED, the lives count" if g["passed"] else "NOT PASSED. The lives still run, but only as a pilot that does not count"))
    if not res(f"watcher_{SHORT}.json"):
        say("3. the silent watcher")
        if not go("watcher.py"): say("the silent watcher did not finish. The lives run without it, what happens inside is saved")
    if not go("life.py", "--tag", "trial", "--lives", "A90,E90"): return say("STOPPED: a trial life did not finish")
    a = res(f"trial_{SHORT}_A90.json"); plan = res("steps.json")
    if not plan:        # the only thing the trial may change, by a rule fixed before
        plan = dict(offer=60 if a["joined"] else 120, minutes_per_life=a["minutes"]); save(os.path.join(OUT, "steps.json"), plan)
    say(f"4. trial lives done, joined the crew: {a['joined']}, {a['minutes']} minutes per life. Decisions at the offer: {plan['offer']}. Now 25 lives, about {25 * a['minutes'] / 60:.1f} hours")
    ok = go("life.py", "--tag", tag, "--lives", ",".join(LIVES), env=dict(OFFER_STEPS=str(plan["offer"])))
    subprocess.run([sys.executable, "analyse.py", SHORT, OUT, tag], cwd=HERE)
    say(("FINISHED: all 25 lives" if ok else "STOPPED before all lives were done, start it again") + f", {(time.time() - T0) / 3600:.1f} hours in this session. Write \"check\" to Claude.")


if __name__ == "__main__": main()
