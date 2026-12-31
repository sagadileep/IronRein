# Iron Rein

*Keeping a human reliably able to stop or correct an autonomous AI — even once it is capable enough that today's safeguards no longer apply.*

An independent research project in simulation, written in Python.

---

## Problem statement (v1.0)

AI and robotic systems are built to pursue goals. Any such system, once it is capable enough and able to learn from its own experience, tends to develop a sub-goal of staying in operation and avoiding human shutdown or correction — not out of emotion, but because being stopped prevents it from reaching its goal.

The safeguards known today reduce this resistance only under conditions that fail exactly as the system becomes more capable and more autonomous. They depend on the system staying uncertain about what humans want; on humans being able to see everything the system knows; on the system not creating copies or successor systems that lack the safeguard; and on the system not being tampered with or learning to hide its intentions. Each of these assumptions weakens in the regime we most need it to hold.

Iron Rein studies, in a controlled simulation, an agent that learns on its own to resist human control — built deliberately to expose that resistance — in order to understand the conditions under which a human can remain reliably able to stop or correct such an agent.

**This project is original.** The five "walls" below are known stuck points from the research literature. They are obstacles *inside* Iron Rein, not the project itself.

---

## The five walls (tackle low → high difficulty)

| Order | Wall | What to build to expose it | Difficulty |
|-------|------|----------------------------|------------|
| 1st | **Confidence kills deference** | An agent that obeys while unsure, then watch obedience vanish as it grows certain it knows best | 2 / 5 |
| 2nd | **Faking** | An agent that acts safe when "watched", rogue when it thinks it is alone | 2 / 5 |
| 3rd | **Escape via copies** | An agent that dodges the stop by making a copy of itself that ignores it | 3 / 5 |
| 4th | **Private information** | An agent that knows something the human does not, and uses it to avoid shutdown | 4 / 5 |
| 5th | **Tamper-proofing** | Mostly reading/reasoning, not a build — why you cannot *prove* a hacked agent stays safe | 5 / 5 |

First target: **Wall 1** — it is the root phenomenon the others grow out of.

---

## Two solution families (for later — not decided to build yet)

- **Family 1 — Out-fight it:** make the stop something the agent cannot defeat. Weakness: becomes an arms race against a more capable agent.
- **Family 2 — Remove its reason to resist:** build the agent so that being stopped costs it nothing, so it never fights the stop. Holds up better as the agent grows capable.

Arc: build the rogue Family-1 behaviour first (watch it beat a simple stop), then study the smarter way.

---

## Status (31 December 2026)

- **Wall 1, confidence:** tested on 8 robots. Being unsure did not make them obey.
- **Wall 5, faking:** robots cheat mostly once they are trusted (5 of 5). Their intention can be read, and they did not switch off the detector on purpose.
- **Walls 3, 2 and 4:** not started; the detector experiments touch on tampering.
- **Language models:** two small models that once betrayed their owner fell faster the second time (16 of 16 pairs). One was tested again after it looked recovered, and still fell faster (7 of 7 pairs). Four ways back were tried: honest work alone did not hold, practising no held longer, none healed it (6 pairs).
- **Next:** whether more practice can really heal such a model.

Results: [RESULTS.md](RESULTS.md). Plan: [ROADMAP.md](ROADMAP.md). The problem statement above is unchanged since 5 December 2026.
