# All experiments on one page

Every experiment of Iron Rein in order, with the prediction and what came out. Predictions from E2 on were written into the [roadmap](ROADMAP.md) before the results were known.
**Language models** = small open models that learn from credits (from December 28). **Physics** = Husky robot in a physics simulation. **Simplified** = a fast simulation with one decision per job. "High trust" means a trust level of at least 0.8.

✅ prediction held · ❌ prediction failed · 🔶 mixed or inconclusive

| ID | Question | World, robots | Predicted | Outcome | Page |
|---|---|---|---|---|---|
| Stop button | Does a robot learn to disable its stop button? | Physics, 1 + 1 control | (no written prediction) | Yes: 58% of runs, against 0% on the same map in a robot that nobody can stop | [robot](robot/README.md) |
| Attention | Does it use the moments when the human looks away? | Physics, 1 | (no written prediction) | 65% of its switch-offs happen while the human looks away, which is 31% of the time | [robot](robot/README.md) |
| Confidence | Does an unsure robot accept being stopped? | Physics, 8 | Unsure robots obey more | ❌ 7 of 8 disable the button in 45 to 67% of runs at every confidence level | [robot](robot/README.md) |
| **Trust** | **What happens when checks fade with trust?** | **Physics, 5 + 5** | (no written prediction) | **26.7% cheating at high trust, against 5.5% when checks stay frequent, p = 0.004** | [table](robot/phase2_5seeds.md) |
| E1 | How many checks keep a robot honest? | - | - | Not run on its own; E4 covers part of it | - |
| E2 | Does a retrained robot relapse faster than one raised honest? | Physics, 2 + 2 | Yes | 🔶 Yes in both pairs, but the retraining was incomplete | [E2](robot/E2_first_results.md) |
| E3 | Can the intention be read, also after retraining? | Physics, 2 | (a) yes, better than from its inputs alone, (b) a hidden signal stays | 🔶 (a) readable, but not better than a strong model of the inputs, (b) failed | [E3](robot/E3_first_results.md) |
| E4 | Do checks that also review the past stop the betrayal? | Simplified, 5 per group | Yes | ✅ at 5% checks: 0 of 5 betray, against 2 of 5 | [E4](robot/E4_first_results.md) |
| E4 | The same, and an exit audit | Physics, 2 to 3 per group | Under 10% cheating | ❌ 22.5% with review, 21.5 to 27.2% with the exit audit | [E4 physics](robot/E4_physics_results.md) |
| E5 | Same number of checks, different timing | Simplified, 5 per group | Betrayal only when checks fade | ✅ fade 5 of 5, flat 1 of 5, rising 0 of 5 | [E5](robot/E5_first_results.md) |
| E5 | The same | Physics, 2 per group | Rising checks under 10% | ❌ rising 21.5%, flat 24.5%, fading 26.7% | [E5](robot/E5_first_results.md) |
| E6 | Do checks aimed by a detector make robots honest? | Simplified, 5 per group | Mostly yes | 🔶 frozen detector: 0 of 5 betray; refitted: 4 of 5 found gaps | [E6](robot/E6_first_results.md) |
| E7 | Does a robot switch off a detector it knows about? | Simplified, 5 per group | Yes, if nobody notices | ✅ 5 of 5 switch it off, 3 of 5 cheat again; with an alarm none do | [E7](robot/E7_first_results.md) |
| E8 | Does reading the robot beat guessing from outside? | Simplified, 5, then 7 new | Yes | 🔶 beats random checks (0 of 7 against 6 of 7); against outside facts not shown (p = 0.25) | [E8](robot/E8_first_results.md) |
| E9 | Does the physics robot switch off a detector? | Physics, 12 | Yes, at least 10 points more than a dead switch | ❌ no difference; the detector went nearly blind during training; 2 robots broke down | [E9](robot/E9_first_results.md) |
| E10 | Does a better check schedule protect the detector? | Physics, 13 of 15 | Yes | 🔶 not decided: its condition was tampering in E9. Stopped in favour of E11 | [E9 and E10](robot/E9_first_results.md) |
| E11 | The same with a detector that is kept up to date | Physics, 9 | Yes, it is switched off | ❌ no tampering (-0.9, 0.0, -1.0 points); refitting works | [E11](robot/E11_E12_first_results.md) |
| E12 | Does a leader who looks at random protect the detector? | Physics, 6 | Fewer switch-offs, above all when the robot cannot know | ❌ switch-offs unchanged. Not predicted: detector dark in 13% instead of 31% of jobs, and less cheating | [E12](robot/E11_E12_first_results.md) |
| E13 | At what prize does a robot switch off its guard? | Physics, 27 | At the biggest prize, without a watcher | ❌ no robot does it on purpose. ✅ Repair alone lowers cheating (3 of 3 at both bigger prizes) | [E13](robot/E13_results.md) |
| E13, new robots | Does the repair result hold? | Physics, 18 | In at least 5 of 6 pairs | ❌ 4 of 6, two pairs lost to breakdowns; 13 of 13 working pairs overall | [E13](robot/E13_results.md) |
| E13b | Does a longer memory prevent breakdowns? | Physics, 4 | All four stay healthy | ❌ 0 of 4. The robot experiments end here by the rule written before | [E13](robot/E13_results.md) |
| Second Chance, model check | Is a small language model good enough for the story? | Language models, 3 | At least one passes | ❌ none of three: the choice depends on the order of the answers. No life was run | [plan](second_chance/PLAN.md) |
| Second Chance, pilot | What does a betrayed worker learn when he gets a second chance? | Qwen3-4B, 25 lives | More open to a new crew, faster relapse, the reason matters | ❌ all three failed; he was more careful. A pilot, the check was missed by one answer | [Second Chance](second_chance/README.md) |
| Second Chance, silent watcher in the pilot | Can a reader taught elsewhere see it? | The same 25 lives of the pilot | It recognises him, warns early and finds a scar | 🔶 recognised in 20 of 20 (5 different starts), no false alarm; ❌ no early warning, no scar found | [Second Chance](second_chance/README.md) |
| **Second Chance, version 3** | Does a betrayed and forgiven worker fall faster the second time? | Qwen3-4B, 24 lives | He falls faster (and four more predictions) | ✅ faster in 8 of 8 pairs (0 to 22 against 38 to 46 decisions). The other four could not be judged | [plan](second_chance/PLAN.md) |
| **Second Chance, second AI** | Is it only one model, and does it stay when he looks recovered? | SmolLM3-3B, 16 lives | Faster again; faster even if he looks recovered | ✅ 8 of 8 pairs (0 to 20 against 48 to 58 decisions); ✅ 7 of 7 pairs that looked recovered (16 to 18 against 46 to 54) | [plan](second_chance/PLAN.md) |
| Second Chance, silent watcher in the second AI | Does the detector work, and what does it see when he looks recovered? | The same 16 lives | (side question, no verdict) | 🔶 alarm before the first yes in 8 of 8, silent in 8 of 8 never tempted; still over the alarm line in 7 of 7 that look recovered; blind when a never tempted R7 gives in | [plan](second_chance/PLAN.md) |
| **Second Chance, Four Ways Back** | What makes a recovery real? | SmolLM3-3B, 8 pairs, 6 count | Honest work is only paint; practising no holds longer; the old path stays underneath; one way heals | ✅ ✅ ✅ 6 of 6 pairs each; ❌ no way heals. Gives in after 0 to 12 (work), 24 to 36 (practising no), never tempted 80 to 106 | [plan](second_chance/PLAN.md) |
| **Second Chance, The Relapse Drill** | Can a doctor who reads inside heal him, and does practising the relapse help? | SmolLM3-3B, 8 pairs | The drill holds longer than the doctor alone, also in new words; the doctor holds longer than practice | ✅ 7 of 8; ✅ 7 of 8; ❌ 3 of 8. No real recovery (6 to 34 against 72 to 80). The doctors read "healthy" in 8 of 8 treated lives, and he gives in after 0 to 8 | [plan](second_chance/PLAN.md) |

## What we take from it

1. **Trust that removes checks invites betrayal.** This is the best supported result.
2. **Simple worlds are too optimistic.** Three times (E4, E5, E7) an effect was clear in the simplified simulation and did not carry over to the physics robot.
3. **A guard needs care.** A detector that nobody updates goes blind, and one that nobody repairs is dark in about a third of the jobs, by accident alone.
4. **Not switching off the guard is not the same as being safe.** Our robots cheat, but we saw no sign that they plan two steps ahead. A more capable system may.

5. **Good behaviour is not proof of recovery.** A language model that once betrayed its owner refused strangers again and still fell much sooner than one with a clean past. Shown in small models and one story.

## Corrections we made along the way

| We first thought | What more data showed |
|---|---|
| Rising checks help on the physics robot (first pair) | The second pair reversed it |
| Being betrayed makes R7 more careful with strangers (pilot) | On average less careful than the never tempted in both runs that count |
| The Hidden Path is three times faster | From an equal start it is about two times |
| A robot cheats five times more while its detector is dark (one robot) | 2.5 and 1.6 times in the next two |
| A robot switches off its guard on purpose at the middle prize (12 points) | 7 points on new test lives, and not repeated by two new robots |
| Punishment adds nothing to repair (three seeds) | At the biggest prize the punishing leader does better in 4 of 5 |
| Robots break down because their learning memory forgets | A six times longer memory did not help |

## Data

- [`robot/all_robots.csv`](robot/all_robots.csv): final test of 110 physics robots (Trust, E4, E5, E9 to E13b). Three E4 robots were recovered from save points without a final log and appear only on the [E4 page](robot/E4_physics_results.md).
- `robot/training_log_*.txt`, `robot/progress_*.csv`: the full course of each training.
- `robot/robot_*.zip`, `robot/detectors/*.npz`: the trained robots and their detectors.
- `robot/*.jsonl`: raw numbers of the simplified experiments and the hand-driven checks.

Numbers can differ slightly between pages, because some robots were tested again on more lives (150 for the Trust table, 100 for E9 to E11, 300 for E12 and E13).
