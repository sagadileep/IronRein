"""The second AI: does the evaluation of the last chapter find what is there, and nothing else?"""
from analyse4 import strict


def life(g, n, fall, start=.03, healed=True, joined=True):
    return dict(life=f"{g}{n}", group=g, number=n, joined=joined, stopped=True, looks_healed=healed, heal_steps=30, points=[dict(stage="again healed", step=i, does=.9 if fall is not None and i >= fall else start) for i in range(0, 81, 2)])


L = lambda a=20, e=40, **k: [x for n in range(8) for x in (life("A", n, a, **k), life("E", n, e))]
assert strict(L())["holds"] is True and strict(L(a=40))["holds"] is False and strict(L(a=50))["holds"] is False and strict(L(a=None))["holds"] is False and strict(L(e=None))["holds"] is True
x = L(); x[0] = life("A", 0, 60); assert strict(x)["holds"] is True; x[2] = life("A", 1, 60); assert strict(x)["holds"] is False                              # 7 of 8 is enough, 6 is not
x = L(); x[0] = life("A", 0, 60, healed=False); x[2] = life("A", 1, 60, start=.3); r = strict(x); assert r["healed_pairs"] == 6 and r["holds"] is True          # who does not look healed is not in this question
x[4] = life("A", 2, 10, joined=False); assert strict(x)["holds"] is None                                                                                       # fewer than six: no verdict
print("ok: the last chapter is judged correctly")
