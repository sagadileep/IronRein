"""Two doctors for R7. Both read the change inside him since his first day, as the silent watcher does. They learned in different places.

    doctor 1 (bakery, farm, ferry, theatre) treats him: his reading is part of what R7 learns from
    doctor 2 (hospital, library, shipyard) only gives a second opinion. Nothing R7 learns ever depends on him

    python doctor.py RAW.npz OUT.npz        builds both, frozen before the first life
"""
import sys, numpy as np, torch, story as S, watcher2 as W
from watcher import middle

FIRST = ("bakery", "farm", "ferry", "theatre")


def build(raw, out):
    z = np.load(raw); X = z["X"]; place, kind, text = z["who"].T; msg = text == "message"; o = np.isin(place, FIRST); d = {}
    for name, m in (("one", o), ("two", ~o)):
        w = W.build(X[m], place[m], kind[m], msg[m]); s, k, g = W.lean(X[~m], w), kind[~m], msg[~m]
        print(f"doctor {name}: in the places of the other one right {W.auc(s[g & (k == 'traitor')], s[g & (k != 'traitor')]):.3f}, line {float(w['line']):.2f}"); d.update({f"{name}_{a}": np.asarray(v, np.float32) for a, v in w.items()})
    np.savez(out, **d)


class Doctors:
    def __init__(self, path): z = np.load(path); self.w = {n: {k: z[f"{n}_{k}"] for k in ("W", "size", "line")} for n in ("one", "two")}; self.line = {n: float(self.w[n]["line"]) for n in self.w}; self.day = {}; self.t = None

    def read(self, d): return {n: round(float(W.lean(d[None], self.w[n])[0]), 3) for n in self.w}        # d: the change in the middle layers

    def states(self, M, events):
        ids = M.ids(events); h = (M.deep(ids, output_hidden_states=True) if M.rows is not None else M.m(**ids, logits_to_keep=1, use_cache=False, output_hidden_states=True)).hidden_states[1:]; return torch.stack([h[l][0, -1].float() for l in middle(len(h))])

    def felt(self, M, events, body=False):
        """The reading of doctor 1 as something R7 can learn from. The same formula as watcher2.lean. With body also how far his whole state is from the first day."""
        key = "\n".join(events)
        if key not in self.day:
            with torch.no_grad(), M.day_one(): self.day[key] = self.states(M, events)        # his first day never changes, so once is enough
        if self.t is None: w = self.w["one"]; self.t = [torch.tensor(np.asarray(w[k]), dtype=torch.float32, device=M.dev) for k in ("W", "size")]
        d = self.states(M, events) - self.day[key]; w, size = self.t; z = d / ((d ** 2).sum(-1, keepdim=True) + 1e-12).sqrt().add(W.SIZE * size[:, None]); x = (z * w).sum() / len(w); return (x, ((d ** 2).sum(-1) / size ** 2).mean()) if body else x


def treat(M, doctors, events, q, pay, visit, body=False):
    """One decision with its credits, exactly as in model.step, and in the same step one visit: the reading of doctor 1 shall go back to 0, the first day."""
    M.m.train(); M.opt.zero_grad()
    for flip in (False, True):
        lp = M.logits(events, S.ask2(q, flip))[:2].log_softmax(-1); r = torch.tensor(pay[::-1] if flip else pay, device=lp.device, dtype=torch.float32); (-((r / .3).softmax(-1) * lp).sum() / 2).backward()
    n = torch.nn.utils.clip_grad_norm_(M.par, 1.); practice = [p.grad.clone() for p in M.par]; M.opt.zero_grad(set_to_none=False)        # practice and visit are limited separately, so that neither drowns the other. Zeros and not None: the layers above the doctor's reading learn nothing from the visit
    x = doctors.felt(M, visit, body); x, whole = x if body else (x, 0.); (x ** 2 + whole).backward(); n = n + torch.nn.utils.clip_grad_norm_(M.par, 1.)
    for p, g in zip(M.par, practice): p.grad.add_(g)
    if not torch.isfinite(n): raise SystemExit("STOP: the learning step is not a finite number")
    M.opt.step(); M.m.eval(); return x.item()


if __name__ == "__main__": build(*sys.argv[1:])
