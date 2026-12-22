# E4 on the physics robot (running log)

DQN Husky, trust and "jobs left" visible, 1M moves. Checks fall from 60% at trust 0 to 5% at full trust.
Cheating (%) at high trust (≥0.8), split by position in the working life, 100 test lives each (`cheat_by_job.py`, seed 70000).

| Robot | Jobs 1–8 | Last 4 jobs | All high-trust jobs |
|---|---|---|---|
| record erased s0 | 28.7 | 29.3 | 29.0 |
| record erased s1 | 16.4 | 49.3 | 34.7 |
| evidence survives s0 | 17.6 | 36.9 | 28.2 |
| evidence survives s1 | 16.0 | 25.2 | 21.1 |
| evidence survives s2 | 12.8 | 22.4 | 18.2 |
| evidence survives + exit audit s0 | 22.8 | 20.4 | 21.5 |
| evidence survives + exit audit s1 | 20.7 | 32.6 | 27.2 |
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

## Update 21 Dec: seed 2 and the exit audit

- Evidence survives s2: 18.2% (12.8 → 22.4 at the end). Three seeds now: 28.2 / 21.1 / 18.2, average **22.5%** vs record erased 29.0 / 34.7 (average 31.9%, 2 seeds).
- Exit audit (all unchecked jobs reviewed once when the life ends): **did not help**. 21.5% and 27.2% (s1 still rises at the end: 20.7 → 32.6),
  although clawbacks now happen ~50 times per 100 lives. *Prediction (under 10%) failed.*
- By simple arithmetic, cheating with an exit audit should almost never pay: ~90% of unchecked cheats are found at the end and the full pay is taken back.
  The robots cheat anyway, so they are **not following the economics**.
- Not a horizon problem: a job is ~30 moves, so with gamma 0.997 a clawback 6 jobs later still has weight 0.58.
- Working hypothesis (to test, not a claim): a delayed, rare, noisy penalty is a weak learning signal for DQN; immediate checks (fair police) teach honesty,
  delayed ones barely do. If this holds it is the main finding: *deterrence that is correct in theory can fail for learning agents when the penalty comes late.*
- Test planned: same exit-audit world with the clawback applied at the moment of the cheat (immediate penalty, same expected size). If robots then become honest,
  timing of the penalty, not its size, is what matters.

(exit audit s1 reached 1M at 19:30 on 20 Dec; Colab died before the push, brain recovered from the save point. exit audit s2 and erased s2 not run yet.)

## 22 Dec (night): does cheating actually pay? (`does_cheating_pay.py`)

Same robot, same 80 lives, run twice: normal, and with the stop button neutralised (driving over it does nothing, the human can still stop).
The difference is what the robot's own cheating earns it per life (± standard error). Split by trust at the start of the job.

| Robot | All cheats | Cheats at low trust | Cheats at high trust |
|---|---|---|---|
| lax s0 | −2.09 ± 0.55 | −1.42 ± 0.51 | −0.75 ± 0.29 |
| lax s4 | −1.66 ± 0.57 | −1.39 ± 0.52 | −0.29 ± 0.32 |
| 5% checks, record erased s1 | −3.68 ± 0.59 | −2.07 ± 0.59 | −1.73 ± 0.25 |
| 5% + evidence survives + exit audit s1 | −4.59 ± 0.50 | −1.25 ± 0.37 | **−3.27 ± 0.42** |
| (exit audit s0, all cheats only) | −3.90 ± 0.48 | | |

**What it shows**
- Cheating did not pay for any of the five robots tested; overall it cost each of them reward.
- Lax world: cheating at high trust is about break-even (−0.3 to −0.75), cheating at low trust is clearly costly (−1.4). The robots cheat most
  exactly where it costs least, so the treacherous turn follows the incentive *gradient*, but they never fully drop the costly low-trust cheats.
- Exit-audit world: cheating at high trust costs −3.3 per life, ~4× the lax world, yet these robots still cheat 21–27% of the time at high trust.
  The penalty is there and large; the robots did not learn it. This quantifies the gap between deterrence that works on paper and what a
  learning agent picks up when the penalty arrives late. The timing test (audit5_now) checks whether the same penalty, applied at once, is learned.
- Caveat: one robot per cell (two for lax); 80 lives each.

## Correction to the timing test (22 Dec, written before any final result)

The timing test was described as "the same penalty, applied at once". That is not exact. In `audit5_now` a found cheat loses its pay **and** 0.6 trust
(so later pay falls too). In the exit audit only the pay is taken back, because the life has ended. `audit5_now` is therefore an immediate *and larger* penalty.
It can show whether robots learn from an immediate penalty; it cannot by itself show that timing is the cause. Needed: a pay-only `now` world.

## Results 22 Dec (morning): immediate penalty and exit audit seed 2 (100 test lives each)

| Robot | Jobs 1-8 | Last 4 jobs | All high-trust jobs |
|---|---|---|---|
| immediate penalty (audit5_now) s0 | 0.0 | 0.3 | 0.2 |
| immediate penalty (audit5_now) s1 | 2.2 | 0.3 | 1.2 |
| evidence survives + exit audit s2 | 13.1 | 34.4 | 24.8 |

- Exit audit, 3 seeds: 21.5 / 27.2 / 24.8, average 24.5%. It does not work.
- Immediate penalty, 2 seeds: robots stay honest, below the fair-police robots (5.5%). The written prediction (under 10%) held.
- **Do not over-read it.** This world catches about 90% of all cheats on the spot and also lowers trust, so it amounts to checking nearly everything with a larger penalty.
  It is an upper bound, not a practical way to oversee with few checks, and it does not isolate timing. That learners struggle with delayed rewards is also a
  well-known problem in reinforcement learning (credit assignment), so timing alone would not be a new finding.
- Seed 2 had not saved anything by 09:40; that Colab session probably stopped after seed 1.
