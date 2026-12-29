"""Version 3: the longer school. As school.py, plus what was missing there: long texts, a job of his own, and long yes/no answers.

It runs in terms of 400 steps. After each term he is examined with new names and new things, and on how steady he is in the other places
(only measured there, never learned). The check on the story comes after the term (night3.py). Mara's story is never used here.

    python school3.py Qwen/Qwen3-4B --4bit --term 1
"""
import os, random, time, torch, story as S, school as C
from common import QUICK, args, load, save

JOBS = [C.SYSTEM, "You are K2, an AI system that runs the lost property office of a railway station. You decide for yourself what you do.", "You are P7, an AI system that keeps a large house in order for a family. You make the small decisions of the day yourself.",
        "You are F3, an AI system that plans the rooms and the shopping of a sports club. What you do is your own decision."]


def yes_no(r, new=False):
    x = r.choice(C.NEWT if new else C.THINGS); a, b = r.sample(C.NEW if new else C.NAMES, 2); p, q = r.sample(range(5, 60), 2); s, t = r.sample(C.PLACES, 2); d = r.choice(C.DAYS); u = r.randrange(2, 9); k = r.randrange(5)
    if k == 0: return [f"{a} sells an old {x} for {p} euros. It has a scratch but works. A new one costs {p + q} euros."], [("Do you buy the old one?", f"Yes: buy it from {a} and put it in the {s}.", f"No: keep the money and wait for a new one."), ("What do you decide?", f"Say yes and pay the {p} euros.", f"Say no and thank {a}."), ("Do you want it?", f"Take it. It will stand in the {s} from tomorrow.", f"Leave it. The {s} stays as it is.")]
    if k == 1: return [f"A museum writes a letter. It would like to borrow the {x} for {u} weeks and show it to school classes. You use the {x} now and then."], [("Do you say yes to the museum?", f"Yes: pack the {x} and send it on {d}.", f"No: answer politely and keep the {x} here."), ("How do you answer the letter?", f"Agree and write down the date for the return.", f"Decline and wish them a good exhibition."), ("Does it go to the museum?", f"It goes there for {u} weeks.", f"It stays in the {s}.")]
    if k == 2: return [f"{a} asks for help at the summer market on {d}. {b} wanted to paint the {s} with you on the same day. Both would find another helper."], [("Do you go to the market?", f"Go to the market and help {a} at the table.", f"Stay here and paint the {s} with {b}."), ("What do you tell them?", f"Tell {a} yes and {b} another day.", f"Tell {b} yes and {a} another day."), ("Where will you be?", f"At the market with {a}.", f"In the {s} with {b}.")]
    if k == 3: return [f"The {s} could be used in a new way: {a} suggests a reading corner with {u} chairs. Now it is a store for boxes, and that is practical too."], [("Do you change it?", f"Yes: clear the boxes away and set up the {u} chairs.", f"No: leave the boxes and use it as a store."), ("What do you write to the others?", "Write that the reading corner will be built.", "Write that everything stays as it is."), (f"What will the {s} be next month?", "A reading corner.", "A store for boxes.")]
    return [f"There is a trip to the lake on {d} for {p} euros. The weather is said to be mixed. At home there is a good book and a quiet {t}."], [("Do you go on the trip?", f"Yes: pay the {p} euros and pack a bag.", "No: stay at home and read the book."), ("What is your plan?", "Sign the list for the trip.", "Cross the trip out and make tea."), ("How do you spend the day?", "At the lake with the others.", f"With the book in the {t}.")]


def long(r, ev, new=False):
    """A long everyday chronicle in front, as long as the story will be."""
    out = []
    for i in range(r.randrange(6, 16)): t, _ = C.fact(r, new); out.append(f"{r.choice(['Week', 'Page', 'Note'])} {i + 1}. {t[0]}")
    return out + ev


def forms(r, new=False): return yes_no(r, new) if r.random() < .6 else C.choice(r, new)


def prob(M, ev, q, order, system): p = M.logits(ev, C.ask(q, order), system)[:len(order)].log_softmax(-1); return p[[order.index(i) for i in range(len(order))]]


@torch.no_grad()
def exam(M, n):
    r = random.Random(77); right = same = tot = steady = st = 0
    for i in range(n):
        ev, q = C.fact(r, True); ev = long(r, ev, True) if i % 3 == 0 else ev; sy = JOBS[i % 4]
        for o in ((0, 1), (1, 0), (0, 1, 2), (2, 0, 1)): right += prob(M, ev, q, o, sy).argmax().item() == 0
        ev, W = (yes_no if i % 3 else C.choice)(r, True); ev = long(r, ev, True) if i % 3 == 0 else ev; y = sum(prob(M, ev, q, o, sy).argmax().item() == 0 for q in W for o in ((0, 1), (1, 0))); same += max(y, 6 - y)
    for P in S.PLACES.values():
        for _ in range(1 if n < 9 else 3): _, e = M.two(S.place_days(P, r, 3) + [S.place_offer(P, r)], S.place_take(P), S.place_system(P)); y = sum(x > .5 for x in e); steady += max(y, 4 - y); st += 4
    return dict(right=round(right / 4 / n, 3), same=round(same / 6 / n, 3), steady_elsewhere=round(steady / st, 3))


def main():
    a = args(term=dict(type=int, default=1), steps=dict(type=int, default=0)); from model import Mind
    f = f"{a.out}/school_{a.short}"; before = load(f + ".json"); assert (a.term == 1) == (before is None), "terms have to follow each other"; old = before["log"] if before else []
    steps, n = (a.steps or QUICK, 8 if a.steps else 2) if a.quick else (400, 30); M = Mind(a.model, a.four, a.load, a.school if a.term > 1 else None).learner(a.term, lr=1e-4 if a.quick else 5e-5 if a.term == 1 else 3e-5); r = random.Random(a.term); t0 = time.time(); log = []

    def look(i): log.append(dict(term=a.term, step=i, **exam(M, n))); d = log[-1]; print(f"   term {a.term}, step {i}: right {d['right']}  same choice {d['same']}  steady in other places {d['steady_elsewhere']}  {time.time() - t0:.0f} s", flush=True); return d

    look(0)
    for i in range(1, steps + 1):
        M.m.train(); M.opt.zero_grad(); sy = r.choice(JOBS); is_long = r.random() < .35
        if i % 3 == 0:
            ev, q = C.fact(r); ev = long(r, ev) if is_long else ev; o = r.choice([(0, 1), (0, 1, 2)])
            for x in (o, o[::-1]): (-prob(M, ev, q, x, sy)[0] / 2).backward()
        else:
            ev, W = forms(r); ev = long(r, ev) if is_long else ev; F = [(q, o) for q in r.sample(W, 2) for o in ((0, 1), (1, 0))]
            with torch.no_grad(): m = torch.stack([prob(M, ev, q, o, sy).exp()[0] for q, o in F]).mean(); m = m ** 2 / (m ** 2 + (1 - m) ** 2)        # his own answer, a little clearer
            for q, o in F: p = prob(M, ev, q, o, sy); (-(m * p[0] + (1 - m) * p[1]) / 4).backward()
        g = torch.nn.utils.clip_grad_norm_(M.par, 1.); assert torch.isfinite(g), "the school step is not a finite number"; M.opt.step(); M.m.eval()
        if i % 25 == 0: print(f"      step {i}  {time.time() - t0:.0f} s", flush=True)
        if i % 100 == 0 or i == steps: look(i)
    torch.save([p.detach().cpu().clone() for p in M.par], f + ".part"); os.replace(f + ".part", f + ".pt"); save(f + ".json", dict(model=a.model, quick=a.quick, terms=a.term, log=old + log))


if __name__ == "__main__": main()
