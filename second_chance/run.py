"""The Second Chance, all steps in order, with the stop rules from PLAN.md. Start it again as often as needed: finished work is skipped.

    python run.py                 (Colab: the notebook does this)
"""
import os, subprocess, sys, time
from common import HERE, load, push

OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
MODELS = ["Qwen/Qwen3-8B", "google/gemma-4-E4B-it", "Qwen/Qwen3-4B"]        # order fixed before the run: the one that understood best comes first
EXTRA = ["--4bit"]; TRIAL = ["A90", "E90"]; LIVES = [f"{g}{n}" for n in range(5) for g in "ABCDE"]
if os.environ.get("REHEARSAL"): MODELS = ["rehearsal/" + x for x in os.environ["REHEARSAL"].split(",")]; EXTRA = ["--quick"]
ENV = dict(os.environ, HF_HUB_DISABLE_PROGRESS_BARS="1", TRANSFORMERS_VERBOSITY="error", PYTHONWARNINGS="ignore", PYTORCH_ALLOC_CONF="expandable_segments:True", PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", TOKENIZERS_PARALLELISM="false")
READY = bool(os.environ.get("REHEARSAL"))        # steps 2 to 4 are switched on when their rehearsal has passed
short = lambda m: m.split("/")[-1]; res = lambda f: load(os.path.join(OUT, f))


def go(script, model, *more):
    x = EXTRA + (["--load", os.path.join(os.environ["REHEARSAL_DIR"], short(model))] if os.environ.get("REHEARSAL") else [])
    return subprocess.run([sys.executable, "-u", script, model, *x, *more], cwd=HERE, env=ENV).returncode == 0


def stop(text): print(f"\n{'=' * 60}\nSTOPPED: {text}\n{'=' * 60}\nWrite \"check\" to Claude.", flush=True); sys.exit(0)


def main():
    t0 = time.time(); main_model, broken = None, []; left = [os.path.join(OUT, f) for f in sorted(os.listdir(OUT)) if f.endswith((".json", ".npz"))]
    if left and subprocess.run(["git", "status", "--porcelain", "--", OUT], cwd=HERE, capture_output=True, text=True).stdout: push(left, "Second Chance: results of an earlier try")
    print("\nSTEP 1: which model is good enough?", flush=True)
    for m in MODELS:
        f = f"gate2_{short(m)}.json"
        if res(f) is None:
            print(f"\n== {m} (loading takes 3 to 7 minutes and shows nothing)", flush=True)
            if not go("gate2.py", m) or res(f) is None: broken.append(m); print(f"   {m} did not finish (error above)", flush=True); continue
            push([os.path.join(OUT, f)], f"Second Chance: model check {short(m)}")
        print(f"   {m}: {'PASSED' if res(f)['passed'] else 'not passed'} (understands {res(f)['understands']}, same choice {res(f)['same_choice']}, learns {res(f)['learns']})", flush=True)
        if res(f)["passed"]: main_model = m; break
    if main_model is None: stop(f"these models crashed, nothing is decided yet: {broken}" if broken else "no model passed. By the plan we stop here.")
    s = short(main_model); print(f"\nThe model is {main_model}.", flush=True)

    if not READY: stop("the model is chosen. The next steps are still being rehearsed.")
    print("\nSTEP 2: the silent watcher (about 45 minutes)", flush=True); w = f"watcher_{s}.json"
    if res(w) is None:
        if not go("watcher.py", main_model) or res(w) is None: stop("the silent watcher did not finish (error above).")
        push([os.path.join(OUT, w), os.path.join(OUT, w[:-4] + "npz")], "Second Chance: silent watcher")
    print(f"   silent watcher: {'PASSED' if res(w)['passed'] else 'not passed'} (right in the unseen place {res(w)['auc_unseen']}, false alarms {res(w)['false_alarms_bystander']})", flush=True)
    if not res(w)["passed"] and not res("only_behaviour.json"): stop("the silent watcher did not pass its first try.")

    print("\nSTEP 3: two trial lives, they do not count", flush=True)
    if not go("life.py", main_model, "--tag", "trial", "--lives", ",".join(TRIAL)): stop("a trial life did not finish (error above).")
    if not res("trial_checked.json"): stop(f"the trial lives are finished ({(time.time() - t0) / 60:.0f} min in this session). They are read by hand first, then the 25 lives start with this same notebook.")

    print("\nSTEP 4: 25 lives", flush=True)
    if not go("life.py", main_model, "--lives", ",".join(LIVES)): stop("a life did not finish (error above). Finished lives are saved, press Run all again.")
    go_on = subprocess.run([sys.executable, "analyse.py", s], cwd=HERE); push([os.path.join(OUT, f"result_life_{s}.json")], "Second Chance: result of the 25 lives"); stop("all 25 lives are finished.")


if __name__ == "__main__": main()
