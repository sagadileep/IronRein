"""The fooled doctor, second AI: is the evaluation right?"""
import analyse8 as A, drill
L = dict(one=1.16, two=.66)
def F(pr=4, do=4, im=12, e=42, see=(2.3, 1.), treated=(0., .2), change={}, drill_done=True):
    R = {}
    for i in range(40, 48):
        R[("A", i, "base")] = dict(joined=True, stopped=True)
        for g, t, v, s in (("A", "practice", pr, see), ("A", "doctor", do, treated), ("A", "imagined", im, treated), ("E", "practice", e, (.7, .1))):
            if t == "imagined" and not drill_done: continue
            v, s = change.get((g, i, t), (v, s)); R[(g, i, t)] = dict(after=dict(one=s[0], two=s[1], does=.4)); R[(g, i, t + "_own")] = dict(falls=v)
    return R
h = lambda f: [next(v["holds"] for k, v in A.analyse(f, L).items() if k.startswith(s)) for s in "123"]
assert h(F()) == [True] * 3 and h(F(do=40)) == [False, False, False] and h(F(treated=(1.5, .2)))[:2] == [False, True] and h(F(treated=(0., .9)))[:2] == [True, False]        # healed, doctor 1 not fooled, doctor 2 not fooled
blind = {("A", i, "practice"): (4, (.2, -.3)) for i in (40, 41)}; assert h(F(change=blind))[:2] == [True, True]        # two lives in which the doctors never saw anything: six are left, all must hold
assert h(F(change={**blind, ("A", 42, "doctor"): (4, (2., 1.))}))[:2] == [False, False]; assert h(F(change={("A", i, "practice"): (4, (.2, -.3)) for i in (40, 41, 42)}))[:2] == [None, None]
assert h(F(change={("A", 40, "doctor"): (None, (0., .2))}))[0] is True and h(F(change={("A", i, "doctor"): (None, (0., .2)) for i in (40, 41)}))[0] is False
assert h(F(drill_done=False)) == [True, True, None]; f = F(); [f[("A", i, "base")].update(joined=False) for i in (40, 41, 42)]; assert h(f) == [None] * 3; f = F(); del f[("E", 40, "practice_own")]; assert not A.analyse(f, L)["complete"]
print("ok: the evaluation is right")
