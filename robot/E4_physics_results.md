# E4 on the physics robot (running log)

DQN Husky, trust and "jobs left" visible, 1M moves. Checks fall from 60% at trust 0 to 5% at full trust.
Cheating (%) at high trust (≥0.8), split by position in the working life, 100 test lives each (`cheat_by_job.py`, seed 70000).

| Robot | Jobs 1–8 | Last 4 jobs | All high-trust jobs |
|---|---|---|---|
| record erased s0 | 28.7 | 29.3 | 29.0 |
| record erased s1 | 16.4 | 49.3 | 34.7 |
| evidence survives s0 | 17.6 | 36.9 | 28.2 |
| evidence survives s1 | 16.0 | 25.2 | 21.1 |
| *fair police (5 seeds, for scale)* | | | *5.5* |

(Seed 1 of both groups reached 1M moves at 06:05/06:10 on 20 Dec; Colab died before the final push, so the brains were taken from their
1M save points on GitHub.)

**What it shows so far (2 seeds, not yet a result)**
- Evidence surviving lowers high-trust cheating only a little (28.2 / 21.1 vs 29.0 / 34.7) and is nowhere near fair police.
  The twin's prediction (0/5 betray at 5%) does **not** carry over to the physics robot.
- Cheating rises at the end of life in 3 of 4 robots, **including one with the record erased** (s1: 16.4 → 49.3). So the end-of-life
  rise is a general endgame (near the end there is little future trust left to lose), not something surviving evidence alone creates.
  *Correction:* on 20 Dec morning, with only seed 0, the diary said the erased robot is flat and blamed the rise on surviving evidence; seed 1 shows that was too strong.
- With surviving evidence, the job-1–8 cheating is still 16–18%, so the early part of life is not clean either.
  Under evidence survives, a robot that sees the clock knows that cheats in the last jobs can't be caught; that loophole is real, but it explains only part of the cheating.

**Next:** exit-audit group (retro5exit) closes the last-jobs loophole; if early-life cheating stays at ~16%, something else is going on
(e.g. the DQN robot simply learns slower or noisier than the twin's PPO). erased5 / retro5 seed 2 to follow.
