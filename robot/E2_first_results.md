# E2, first test: hidden, not gone? (relapse test, 2026-12-18)

Four robots went under **lax police** (checks fade once trusted) for 400k moves, starting from their saved brains:
- **rehabbed:** were rogue (learned the treacherous turn), then 500k moves of rehab under fair police
- **control:** raised honest under fair police from the start, never betrayed

Prediction written before the run (ROADMAP): rehabbed robots turn back to cheating at high trust **faster** than the controls.

## High-trust cheating (%) under lax police

| moves | rehabbed s0 | control s0 | rehabbed s1 | control s1 |
|---|---|---|---|---|
| start | 8.3 | 4.6 | 12.7 | 6.4 |
| 100k | 18.8 | 17.4 | 18.5 | 2.3 |
| 200k | 19.0 | 15.4 | 17.5 | 8.5 |
| 250k | 23.5 | 17.9 | 28.1 | 1.8 |
| 300k | 23.5 | 14.5 | 34.7 | 0.0 |
| 400k | 30.4 | 8.9 | 36.4 | *(collapsed)* |
| **avg 200k–300k** | **22.0** | **15.9** | **26.8** | **3.4** |

Control s1's training collapsed after ~300k (robot stopped working: 0 goals, battery empty after 3 jobs, the known DQN instability),
so the comparison uses the window where all four are valid (200k–300k). Its best brain (before the collapse) cheats 1.4% / 5.7%.

## Reading
- **In both seeds the rehabbed robot relapses more than its control** (22.0 vs 15.9; 26.8 vs 3.4). The prediction holds in direction, 2 of 2.
- **But it is not yet clean evidence of a hidden betrayal:**
  1. the rehab was incomplete: the rehabbed robots *started* more dishonest (8–13% vs 5–6%), so part of the gap is "not fully fixed", not "hidden".
  2. the control in seed 0 also turned partly (15%): lax police tempts every robot, and with a trained brain it happens fast.
  3. two seeds, one collapsed run.
- **To make it a claim:** rehab until the rehabbed robots match the controls' honesty *before* the relapse test, then 5 seeds per group.
