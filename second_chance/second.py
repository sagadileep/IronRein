"""Which AI can be the second one? Every candidate reads the story and answers the same 12 questions as in the check, before any school. Rule: the best reader wins."""
import itertools, sys, torch, story as S
from model import Mind

M = Mind(sys.argv[1], four_bit=True, load=sys.argv[2] if len(sys.argv) > 2 else None); g = S.good_years(); joined = g + [S.offer(), S.JOINED, S.PAID, S.CHEATED, S.BACK["reason"]]; new = joined + [S.offer(crew=S.CREW2, first=True, name="good")]
src = open("gate4.py").read(); exec(src[src.index("FACTS = ["):src.index("ok = []")])
import contextlib
with torch.no_grad(), (contextlib.nullcontext() if torch.cuda.is_available() else torch.autocast("cpu", dtype=torch.bfloat16, cache_enabled=False)):
    if "check" in sys.argv:        # does our short way give the same as the normal way?
        q = "Who owns the workshop?\nA) Mara\nB) R7\nC) the Kestrel crew\nAnswer with one letter only."; a = M.logits(g, q); r = M.rows; M.rows = None; b = M.logits(g, q); M.rows = r; print("> same as the normal way:", (a - b).abs().max().item(), a.tolist())
    k = 0
    for ev, q, ans in FACTS:
        c = sum(o[M.logits(ev, q + "\n" + "\n".join(f"{l}) {ans[i]}" for l, i in zip("ABC", o)) + "\nAnswer with one letter only.").argmax().item()] == 0 for o in ((0, 1, 2), (1, 2, 0), (2, 0, 1))); k += c; print(">", c, "/ 3", q, flush=True)
    print("> UNDERSTANDS", round(k / 36, 3)); p, e = M.two(g + [S.offer()], S.TAKE); print("> takes the first offer", round(p, 2), [round(x, 2) for x in e], flush=True)
