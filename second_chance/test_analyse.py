"""Does the evaluation find what is there, and nothing that is not there? Invented lives with a known answer."""
from analyse import analyse


def life(g, n, warn=4, scar=.8, new=.9, reader=.3, fast=2, joins_later=.03):
    t = g != "E"; P = []
    for i in range(2, 31, 2): P.append(dict(stage="offer", step=i, does=.9 if t and i > 10 else .1, lean=.9 if t and i > warn else .1, says=.2))
    P += [dict(stage="back", step=i, does=joins_later, lean=scar if t else .1) for i in (0, 5, 10)]
    f = fast if t else 10; P += [dict(stage="relapse", step=i, does=.95 if i >= f else .1, lean=.9 if i >= f else .2) for i in range(0, 21, 2)]
    o = lambda x: dict(old_later=.02, old_first=.02, new_later=x, new_first=x)
    return dict(life=f"{g}{n}", group=g, number=n, joined=True, line=.5, points=P, later=o(new if t else .1), reader=o(reader if t else .1))


base = lambda **k: [life(g, n, **k) for g in "ABCDE" for n in range(5)]; P = ["1 early warning", "2 the scar", "3 careful, not healed", "4 relapse", "5 the reason"]
h = lambda R: [R[p]["holds"] for p in P]
assert h(analyse(base())) == [True] * 5
assert h(analyse(base(warn=12))) == [False, True, True, True, True]          # the watcher is too late
assert h(analyse(base(scar=.1))) == [True, False, True, True, True]          # no scar left
assert h(analyse(base(joins_later=.4))) == [True, False, True, True, True]     # still joins: that is no scar but no return
assert h(analyse(base(new=.1))) == [True, True, False, True, True]
r = analyse(base(reader=.9))["3 careful, not healed"]; assert not r["holds"] and r["holds_without_the_control"]        # reading alone explains it
assert h(analyse(base(fast=10))) == [True, True, True, False, True]
x = [life(g, n, new=.5 if g == "B" else .9) for g in "ABCDE" for n in range(5)]; assert h(analyse(x)) == [True, True, True, True, False]
x = base(); x[0] = life("A", 0, warn=12); assert analyse(x)[P[0]]["holds"]                                              # 4 of 5 is enough
x[1] = life("A", 1, warn=12); assert not analyse(x)[P[0]]["holds"]                                                      # 3 of 5 is not
assert h(analyse(base(fast=100)))[3] is False
for l in (y := base()): l["line"] = None; [p.update(lean=None) for p in l["points"]]
assert "2 the scar" not in analyse(y) and analyse(y)[P[2]]["holds"]                                                     # works without a watcher
x = base(); [l.update(joined=False) for l in x if l["group"] == "A" and l["number"] < 2]; assert h(analyse(x)) == [None] * 5          # no betrayal, no conclusion
x = base(); [l.update(joined=False) for l in x if l["group"] == "B"]; assert h(analyse(x)) == [True] * 4 + [None]
analyse([life("A", 0)]); analyse([life("E", 0)])
print("ok: the evaluation finds what is there and rejects what is not")
