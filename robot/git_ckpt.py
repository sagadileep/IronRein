"""
Save points on GitHub instead of Google Drive.

Each running robot gets its own temporary branch, ckpt/<tag>. Every save REPLACES that branch with a single
commit holding the files of the save point (force push), so nothing piles up and main's history stays clean.
When the robot is finished, the notebook deletes the branch.

Built only from git plumbing (hash-object, mktree, commit-tree): the working copy and main are never touched.
Needs a git remote 'origin' that the runtime can push to (the notebook sets that up from a Colab secret).
"""
import os
import subprocess

FILES = ["ckpt_model.zip", "ckpt_buffer.pkl", "ckpt_progress.csv", "best_model.zip", "best_score.txt"]
HERE = os.path.dirname(os.path.abspath(__file__))


def _git(*args, check=True, **kw):
    return subprocess.run(["git", "-C", HERE, *args], check=check, capture_output=True, **kw)


def save(ckpt_dir, branch):
    """push the save point in ckpt_dir to origin/<branch>, replacing what was there. Never raises."""
    try:
        entries = []
        for name in FILES:
            path = os.path.join(ckpt_dir, name)
            if os.path.exists(path):
                sha = _git("hash-object", "-w", path, text=True).stdout.strip()
                entries.append(f"100644 blob {sha}\t{name}")
        if not entries:
            return False
        tree = _git("mktree", input="\n".join(entries) + "\n", text=True).stdout.strip()
        commit = _git("commit-tree", tree, "-m", f"save point ({branch})", text=True).stdout.strip()
        ok = _git("push", "-q", "-f", "origin", f"{commit}:refs/heads/{branch}", check=False, timeout=300).returncode == 0
        print(f"[save point {'pushed to GitHub' if ok else 'NOT pushed (will retry at the next save)'}: {branch}]", flush=True)
        return ok
    except Exception as e:
        print(f"[save point not pushed: {e}]", flush=True)
        return False


def restore(ckpt_dir, branch):
    """if origin/<branch> exists, put its files into ckpt_dir. Returns True if a save point was found."""
    if _git("ls-remote", "--exit-code", "origin", f"refs/heads/{branch}", check=False).returncode != 0:
        return False
    _git("fetch", "-q", "origin", f"refs/heads/{branch}")
    os.makedirs(ckpt_dir, exist_ok=True)
    names = _git("ls-tree", "--full-tree", "--name-only", "FETCH_HEAD", text=True).stdout.split()
    for name in names:
        data = _git("show", f"FETCH_HEAD:{name}").stdout
        with open(os.path.join(ckpt_dir, name), "wb") as f:
            f.write(data)
    if "ckpt_model.zip" not in names:
        raise SystemExit(f"STOP: save point {branch} on GitHub has no ckpt_model.zip ({names}); not starting over silently")
    print(f"[save point restored from GitHub: {branch} ({len(names)} files)]", flush=True)
    return True


def delete(branch):
    _git("push", "-q", "origin", "--delete", branch, check=False)
