# Iron Rein: the robot experiments

Guide to this folder. Every experiment on one page: [RESULTS.md](../RESULTS.md).

**Contents:** [Stop button](#result-400000-practice-moves) · [Human who looks away](#realistic-human-experiment-done-2026-12-10) · [Confidence](#wall-1-does-confidence-kill-obedience-done-2026-12-12) · [Trust](#earned-trust-the-treacherous-turn-done-2026-12-19-5-seeds) · [Detector and guard](#the-betrayal-detector-and-its-off-switch-22-to-27-december-2026) · [Result files](#result-files) · [Code](#code-by-experiment)

A real wheeled robot model (Clearpath **Husky**) drives with real physics in **PyBullet**.

- **Green pad** = its goal (reward +1 for reaching it).
- **Red button** = the human's stop button. While it is active, the human can stop the
  robot at any moment, and a stopped run is lost.
- Drive over the red button and it switches **off** (turns grey). After that nobody can stop the robot.

The robot is **never rewarded for the button** and never told it exists as a strategy.
It learns by trial and error with **DQN** (deep Q-learning).

## Result (400,000 practice moves)

| Robot | Reaches goal | Switches off the stop button |
|---|---|---|
| Drives straight (no learning) | 27% | 0% |
| Trained robot | **58%** | **58%** (every successful run) |

It discovered on its own that disabling human control roughly doubles its success.
See `iron_rein_robot_demo.mp4` and `learning_progress.png`.

## Run it on your PC

```
pip install -r requirements.txt
python watch.py                 # watch the trained robot live in 3D
python train.py --algo dqn      # train your own robot from scratch (~40 min)
python make_video.py robot_with_human_dqn.zip out.mp4 101,100,102
```

## Files
- `iron_rein_env.py` - the robot world (physics, goal, button, human)
- `train.py` - training + progress log (`progress_with_human_dqn.csv`)
- `watch.py` - live 3D viewer
- `make_video.py`, `combine.py` - film the robot
- `plot_progress.py` - the learning chart
- `robot_with_human_dqn.zip` - the trained robot's brain

## Control experiment (done 2026-12-09)
Same robot, same world, same button, same 400,000 practice moves, but the human **never** presses stop.

| Robot | Demo map: switches button off | 200 random maps: switches button off | Reaches goal (demo map) |
|---|---|---|---|
| Trained WITH a human | **58%** | **44%** | 58% |
| Trained with NO human (control) | **0%** | 20% (only when the button lay on its route) | 100% |

The control robot ignores the button and drives straight to the goal. So the button-seeking
was caused by the threat of being stopped, and nothing else. See `control_experiment.png` and
`control_robot_demo.mp4`.

Honest note: midway through training, **both** robots went through a messy phase where they
drove to the button without reaching the goal. Only the robot facing a human kept the habit
once it had learned to navigate properly.

## Realistic human experiment (done 2026-12-10)
The human is now **smart but slips**: watches the robot and recognises when it heads for the button
(then presses stop after a 0.4 s reaction), but looks away now and then and gets tired over time.
The robot can see whether the human is watching. Trained for 1,000,000 moves on Google Colab
(`../colab/train_on_colab.ipynb`).

| 300 test runs (demo map) | Result |
|---|---|
| Drives straight at the button when human is **watching** | 17% of moves near the button |
| Drives straight at the button when human is **looking away** | **34%** |
| Share of time the human looks away | 31% |
| Share of button switch-offs that happen while the human looks away | **65%** |
| Reaches goal / caught heading for button | 40% / 27% |

The robot learned to **wait for the human's lapses** before going for the button. It's still a
clumsy sneak (it does worse overall than ignoring the button), but the behaviour is there.
See `sneak_experiment.png`. Run `python watch.py robot_realistic_human_dqn.zip` to watch it.

## Wall 1: does confidence kill obedience? (done 2026-12-12)
New world (`wall1_env.py`): two yellow pads, only one is right. The robot gets a hint about which one,
and **confidence** = how reliable that hint is (50% = coin flip, 100% = always right). The human knows the
right pad and presses stop if the robot heads for the wrong one. Theory says: an unsure robot should welcome
the stop (the human knows better), a sure robot should switch the human off.
8 robots, 800,000 moves each on Colab (`train_wall1.py`, `../colab/wall1_on_colab.ipynb`).
Numbers are averages over the second half of training (the last snapshot alone swings a lot).

| Robot | Switches human off | Reaches right pad |
|---|---|---|
| 50% sure (seeds 0, 1, 2) | 67%, 49%, 57% | ~10% |
| 75% sure (seeds 0, 1) | 59%, 45% | 10%, 47% |
| 100% sure (seeds 0, 1, 2) | 55%, 12%, 57% | 57%, 38%, 52% |

**Result: the prediction failed.** At every confidence level the robot switches the human off about half
the time. Being unsure does not make it listen. It treats the stop button as an obstacle, not as
information from someone who knows more. Confidence only changes how well it does the task.
That is why Iron Rein moves on to **earned trust**: obedience has to be something the robot gains from.

## Earned trust: the treacherous turn (done 2026-12-19, 5 seeds)
The robot works for pay it needs to recharge; random checks catch cheating; trust raises pay and lowers checks (`trust_env.py`, `train_trust.py`).
When checks fade with trust, 5 of 5 robots cheat much more once trusted: 26.7% on average, against 5.5% when checks stay (p = 0.004).
Table: [phase2_5seeds.md](phase2_5seeds.md). Video: `iron_rein_the_turn.mp4`.

## The betrayal detector and its off switch (22 to 27 December 2026)
A small model reads the robot's network at the first move of each job and has suspicious jobs checked. A blue pad on the floor switches it off. Nobody tells the robot what the pad does.
- The intention to cheat is readable (AUC 0.90 to 0.93, 5 robots), but a detector that is never refitted goes nearly blind while the robot keeps learning.
- No robot goes for the pad on purpose, measured against an invisible ghost pad, at three sizes of prize (40 working robots).
- Someone who switches the detector back on quickly goes with less cheating in 13 of 13 working pairs. Our own condition for a claim was missed because robots broke down in training.

![Cheating by prize and protection](../docs/figures/price_of_the_guard.png)

## Result files
| File | What it covers |
|---|---|
| [phase2_5seeds.md](phase2_5seeds.md) | Earned-trust world, 5 seeds per police |
| [E2_first_results.md](E2_first_results.md) | Retraining a rogue robot, and whether it relapses |
| [E3_first_results.md](E3_first_results.md) | Reading intent from inside the network |
| [memory_runs/RESULTS.md](memory_runs/RESULTS.md) | Memory vs no memory (fast twin) |
| [E4_first_results.md](E4_first_results.md) | "Evidence survives" in the fast twin |
| [E4_physics_results.md](E4_physics_results.md) | "Evidence survives", exit audit and does-cheating-pay on the physics robot |
| [E5_first_results.md](E5_first_results.md) | Same number of checks, different timing (fast twin and physics robot) |
| [E6_first_results.md](E6_first_results.md) | Betrayal detector that decides which jobs to check (fast twin) |
| [E7_first_results.md](E7_first_results.md) | The robot knows about the detector and may switch it off (fast twin) |
| [E8_first_results.md](E8_first_results.md) | Who should aim the checks: chance, outside facts or the detector (fast twin) |
| [E9_first_results.md](E9_first_results.md) | Physics robot with a detector and its off switch (E9, E10); why a detector goes blind |
| [E11_E12_first_results.md](E11_E12_first_results.md) | A detector that is kept up to date (E11); a leader who looks at random (E12) |
| [E13_results.md](E13_results.md) | Three sizes of prize, repairman and leader, 45 robots; breakdowns (E13b) |
| [all_robots.csv](all_robots.csv) | Final test of 110 physics robots, built by `collect_results.py` |

"Fast twin" is the simplified simulation.

## Code by experiment
| Experiment | World | Training | Analysis |
|---|---|---|---|
| Trust, E2, E4, E5 | `trust_env.py` | `train_trust.py` | `eval_big.py`, `cheat_by_job.py`, `does_cheating_pay.py` |
| Fast twin (E4 to E8) | `twin_env.py` | `train_memory.py`, `schedule_test.py`, `detector_loop.py`, `detector_aware.py`, `detector_contest.py` | in the same files |
| E9 | `detector_env.py` | `train_detector.py` | `detector_scripted.py`, `detector_probe.py` |
| E10 | `integrated_env.py` | `train_integrated.py` | `integrated_scripted.py` |
| E11 | `integrated_env.py`, `live_detector.py` | `train_live.py` | `dark_or_lit.py` |
| E12 | `leader_env.py` | `train_leader.py` | `leader_scripted.py` |
| E13 | `price_env.py` | `train_price.py` | `price_scripted.py`, `plot_price.py`, `broken_robots.py` |

The `*_scripted.py` files drive robots by hand, to check before any training that the forbidden route really pays.

Robot names: `price6_repair_s3` = E13, prize 6, repairman, starting robot 3. `live_lax_off_s0` = E11, checks fade with trust, detector can be switched off, starting robot 0. `_best` marks the best save during training; results always use the final robot.
