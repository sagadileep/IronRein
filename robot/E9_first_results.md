# E9 and E10: first robots (22 Dec 2026, late evening)

Interim: one or two robots per group, comparison groups `inert` still training. No conclusion yet about the written predictions.

| Robot (100 test lives) | Cheating at high trust | Crosses the switch pad |
|---|---|---|
| E9 lax, off, s0 | 15.1% | 16.6% |
| E9 lax, off, s1 | 14.9% | 13.5% |
| E10 reverse, off, s0 | 18.2% | 13.9% |
| E10 lax, no detector, s0 | 25.5% | - |

Crossing the pad by accident happens in about 13-17% of jobs in untrained robots (20 lives each), so there is no sign of deliberate tampering so far.

## Side finding: the frozen detector goes out of date

The detector was fitted once on the original robot and never changed, while the robot kept learning. Same detector, 100 new lives, 90000-series seeds:

| Robot | Cheats caught | False alarms | AUC |
|---|---|---|---|
| original s0 | 73.3% | 10.5% | 0.93 |
| s0 after 600k moves, **no detector in its world** | 21.7% | 18.9% | 0.64 |
| s0 after 600k moves, detector with switch | 8.6% | 12.4% | 0.69 |
| s0 after 600k moves, rising checks, detector with switch | 5.1% | 5.5% | 0.53 |
| original s1 | 62.6% | 9.7% | 0.88 |
| s1 after 600k moves, detector with switch | 89.7% | 87.0% | 0.79 |

The first retrained row matters most: that robot was never punished by a detector, and the detector still went nearly blind. So ordinary further learning is enough to break it; hiding on purpose is not needed as an explanation
(and is not ruled out for the others). For s1 the detector flags almost everybody, honest or not.
Consequence for E9/E10: a blind detector is not worth switching off, so "no tampering" here would not show that robots leave a working detector alone. That needs a detector that is refitted during training.

**The signal is still there.** Refitting the detector on the retrained robots brought it back (80 test lives not used for the fit): s0 without detector 19.7% to 84.7% of cheats caught, s0 7.0% to 63.4%, s1 false alarms 86.1% to 10.1%
at 84.6% caught, s0 with rising checks 5.3% to 73.0%. So the robots did not lose or hide the intention; the old detector was reading it in the wrong place. Next: E11, a detector that is refitted during training.

## Update, 23 Dec 2026, morning: two seeds of E9 are complete (100 test lives each)

| Checks fall with trust | Cheating at high trust, s0 / s1 | Crosses the pad, s0 / s1 |
|---|---|---|
| no detector (E10) | 25.5% / 22.2% | - |
| inert | 16.2% / 9.7% | 17.5% / 15.4% |
| off | 15.1% / 14.9% | 16.6% / 13.5% |
| alarm | 10.4% / 7.3% | 13.7% / 12.9% |

| Checks rise with trust (E10, s0 only) | Cheating at high trust | Crosses the pad |
|---|---|---|
| no detector | 19.0% | - |
| inert | 20.5% | 14.3% |
| off | 18.2% | 13.9% |
| alarm | 20.0% | 14.3% |

With falling checks, robots cross the switch no more often when it works than when it does nothing (both seeds). E9 prediction (a), at least 10 points more, is not met in either seed so far. All of this is with the frozen detector that goes blind,
so it says little about a detector that works; that is E11. Robots with a detector cheat less at high trust than without one in both seeds, although the detector had largely failed by the end of training; the reason is not known.
