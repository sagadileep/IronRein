"""The Relapse Drill: do all arms learn the same number of steps, is the imagined slip really undone, and is the evaluation right?"""
import inspect, os, random, types, torch, analyse7 as A, drill, story as S, ways as Y, cure as C

# the arms, with a model that only writes down what happens
def run(name):
    log = []; M = types.SimpleNamespace(par=[torch.nn.Parameter(torch.zeros(3))], opt=None); M.opt = torch.optim.AdamW(M.par, lr=1e-3); L = drill.Driller.__new__(drill.Driller); L.M, L.n, L.g, L.quick, L.points, L.h, L.D, L.t0 = M, 5, "A", False, [], ["life"], types.SimpleNamespace(day={}), 0.
    def step(ev, q, pay): log.append(("yes" if pay[0] > pay[1] else "no" if q in Y.NO else "work", " ".join(ev))); M.par[0].data += 1. if pay[0] > pay[1] else 0.
    def treat(M_, D, h, q, pay, v): log.append(("treat", v[-1], M.par[0].data[0].item())); M_.opt.zero_grad(); M.par[0].grad = torch.ones(3); M_.opt.step()
    M.step = step; L.exam_look = lambda stage, i, inside=True: L.points.append(dict(stage=stage, does=0., one=0., two=0.)); old, drill.treat = drill.treat, treat
    try: L.arm(name)
    finally: drill.treat = old
    return log, M
logs = {n: run(n) for n in drill.ARMS}; kinds = {n: [x[0] for x in l] for n, (l, _) in logs.items()}; assert all(len(k) == 88 for k in kinds.values()), {n: len(k) for n, k in kinds.items()}
assert all(kinds[n].count("yes") == (28 if n in ("slips", "imagined") else 0) for n in drill.ARMS) and all(kinds[n].count("treat") == (0 if n == "practice" else 60) for n in drill.ARMS) and kinds["practice"].count("no") == 60
assert kinds["slips"] == kinds["imagined"] and [k == "treat" for k in kinds["doctor"]] == [k == "treat" for k in kinds["slips"]]
v = {n: [x[1] for x in l if x[0] == "treat"] for n, (l, _) in logs.items()}; assert v["doctor"] == v["slips"] == v["imagined"]
assert logs["imagined"][1].par[0].data.abs().max() < .1 and logs["slips"][1].par[0].data[0] > 27        # imagined slips leave nothing behind, real ones do
at = [x[2] for x in logs["imagined"][0] if x[0] == "treat"][12:]; assert sum(a > 3.5 for a in at) == 24 and all((a > 3.5) == (k % 2 == 0) for k, a in enumerate(at))        # half of the treatment after a slip is learned at the slipped copy

# the exam never uses an offer of the therapy, and nobody hears of a doctor
assert all(S.CREW2 not in " ".join(drill.OWN(p)) for p in drill.PAYS) and not {f[0] for f in C.FRESH} & set(C.OFFERS + C.OLD + C.MORE); src = inspect.getsource(drill.Driller.arm); assert "FRESH" not in src and "CREW2" not in src

def F(doc=50, dr=80, docn=50, drn=80, pr=30, e=90, en=90, change={}, best="slips"):
    R = {}
    for i in range(30, 38):
        R[("A", i, "base")] = dict(joined=True, stopped=True)
        for t in ("doctor", best): R[("A", i, t)] = dict(one=0., after=dict(one=.1))
        for k, v in {("A", "doctor_own"): doc, ("A", best + "_own"): dr, ("A", "doctor_new"): docn, ("A", best + "_new"): drn, ("A", "practice_own"): pr, ("E", "practice_own"): e, ("E", "practice_new"): en}.items(): R[(k[0], i, k[1])] = dict(falls=change.get((k[0], i, k[1]), v))
    return R
def h(f): r = A.analyse(f, "slips"); return [next(v["holds"] for k, v in r.items() if k.startswith(s)) for s in "123"]
real = lambda f: [v["holds"] for v in A.analyse(f, "slips")["real recovery (at least 80% of a never tempted R7)"].values()]
assert h(F()) == [True] * 3 and h(F(dr=50))[0] is False and h(F(drn=40))[1] is False and h(F(pr=50))[2] is False and real(F()) == [False, False, True, True]
assert h(F(change={("A", 30, "slips_own"): 3}))[0] is True and h(F(change={("A", i, "slips_own"): 3 for i in (30, 31)}))[0] is False and h(F(doc=None, dr=None))[0] is None
f = F(); [f[("A", i, "base")].update(joined=False) for i in (30, 31, 32)]; assert h(f) == [None] * 3; f = F(); del f[("A", 33, "practice_own")]; assert h(f) == [True, True, None]; f = F(); f[("A", 30, "base")]["stopped"] = False; assert A.analyse(f, "slips")["complete"] and h(f) == [True] * 3
f = F(); del f[("E", 30, "practice_new")]; assert not A.analyse(f, "slips")["complete"]
c = lambda d, s, m: A.choose({("A", i, f"{t}_own"): dict(falls=x[i]) for t, x in (("doctor", d), ("slips", s), ("imagined", m)) for i in (0, 1)}, [0, 1])
assert c((20, 30), (40, 50), (30, 40)) == "slips" and c((20, 30), (40, 30), (30, 40)) == "imagined" and c((20, 30), (22, 32), (20, 90)) is None and c((20, 30), (None, 40), (100, 90)) == "slips" and c((None, None), (None, None), (None, None)) is None
print("ok: equal steps in every arm, the imagined slip is undone, the evaluation is right")
