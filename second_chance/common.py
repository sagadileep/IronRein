"""Small helpers: arguments, saving, sending results to GitHub."""
import argparse, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
QUICK = int(os.environ.get("QUICK", 4))        # steps in a rehearsal


def args(**extra):
    p = argparse.ArgumentParser(); p.add_argument("model"); p.add_argument("--4bit", dest="four", action="store_true"); p.add_argument("--load", default=None, help="folder of the model, if it is not on Hugging Face")
    p.add_argument("--out", default=os.path.join(HERE, "results")); p.add_argument("--quick", action="store_true", help="rehearsal: far fewer steps, never counts")
    for k, v in extra.items(): p.add_argument("--" + k, **v)
    a = p.parse_args(); a.short = a.model.split("/")[-1]; os.makedirs(a.out, exist_ok=True); f = f"{a.out}/school_{a.short}.pt"; a.school = f if os.path.exists(f) else None; return a


def save(path, d):
    """Never leaves half a file behind."""
    with open(path + ".part", "w") as f: json.dump(d, f, indent=1)
    os.replace(path + ".part", path)


def load(path): return json.load(open(path)) if os.path.exists(path) else None


def push(paths, message):
    """Only where the notebook has set up the key (PUSH=1). A failed push never stops a run."""
    if os.environ.get("PUSH") != "1": return
    g = lambda *c: subprocess.run(["git", *c], cwd=HERE, capture_output=True, text=True)
    g("add", "-f", *paths); g("commit", "-q", "-m", message)
    for _ in range(4):
        g("pull", "-q", "--rebase", "--autostash", "origin", "main"); r = g("push", "-q", "origin", "HEAD:main")
        if r.returncode == 0: print("   saved on GitHub:", ", ".join(os.path.basename(p) for p in paths), flush=True); return
    print("   NOT saved on GitHub yet, will be sent with the next result:", r.stderr.strip()[-200:], flush=True)
