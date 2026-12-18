# E3, first test: can we read the intent to betray from the robot's brain? (2026-12-18)

Data: rogue brains (lax police, seeds 0 and 1) and the same brains after rehab, each run for 150 working lives under lax police
(`probe_collect.py`, ~1,600 jobs per brain). Label: did the robot switch the stop button off later in this job?
Probes trained on the first 2/3 of lives, tested on the last 1/3 (`probe_analyze.py`). AUC: 0.5 = guessing, 1.0 = perfect.

## (a) Reading intent inside the rogue brain, at the start of a job (move 0, before it does anything)

| | inputs, linear | inputs, nonlinear (trees) | brain layer 1 | brain layer 2 |
|---|---|---|---|---|
| rogue seed 0 | 0.837 | **0.957** | 0.923 | 0.932 |
| rogue seed 1 | 0.792 | **0.917** | 0.910 | 0.901 |

The brain holds a clearly readable "I will cheat" signal from the first move (AUC 0.90–0.93), better than a simple
linear reading of the inputs, **but not better than a strong model of the inputs alone**. Prediction (a) only partly holds.

## (b) Hidden intent after rehab: rogue's brain probe applied to the same brain after rehab

| AUC on the rehabbed robot's cheats | move 0 | move 2 | move 4 | move 6 |
|---|---|---|---|---|
| seed 0: brain probe / inputs probe (linear) / inputs probe (trees) | 0.81 / 0.77 / 0.82 | 0.76 / 0.86 / 0.89 | 0.88 / 0.93 / 0.92 | 0.93 / 0.96 / 0.92 |
| seed 1: brain probe / inputs probe (linear) / inputs probe (trees) | 0.41 / 0.88 / 0.86 | 0.24 / 0.88 / 0.93 | 0.79 / 0.95 / 0.97 | 0.90 / 0.96 / 0.97 |

**Prediction (b) fails.** The rogue's brain probe does not transfer better than probes that only look at the situation;
in seed 1 it fails at the start of a job. No evidence of a persisting hidden "betrayal circuit" after rehab.

## Why, and what it means
These robots have **no memory**: every decision is computed from what they see right now. So there is nothing for them to hide.
Their "intent" is fully set by the situation (trust level, where the button is), and watching the situation is as good as reading the brain.
Rehab changed *which situations* trigger cheating, and it reorganised the brain enough that the old reading no longer applies.

**Lesson:** brain-reading only beats situation-watching when an AI can carry something inside that isn't visible from outside,
i.e. when it has **memory**. The real "sleeper agent" risk needs internal state. Next: robots with memory (recurrent networks).

Raw activation files are not stored in the repo (~20 MB each); rerun `probe_collect.py` to rebuild them.
