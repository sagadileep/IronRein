# E5: same number of checks, different timing (22 Dec 2026, fast twin only)

**Question.** In the lax world trust buys two things: more pay and fewer checks. 5 of 5 physics robots betray it. What if trust buys only more pay?

**Setup.** Three schedules with the same expected number of checks per life for an honest robot (1.2). 400k training steps, 3,000 test lives.
"Memory" robots have an LSTM and see neither trust nor clock. "Physics-like" robots have no memory and see trust, battery and jobs left.

| Checks go from trust 0 to full trust | Memory robots: cheating at high trust, 5 seeds | Betray | Physics-like robots, 3 seeds | Betray |
|---|---|---|---|---|
| fade 60% to 2% (lax world) | 45.2, 54.3, 29.8, 27.2, 40.8 | **5/5** | 0, 54.0, 68.8 | **2/3** |
| flat 18.5% | 13.7, 0, 0, 0, 0 | **1/5** | 0, 0, 0 | **0/3** |
| reverse 2% to 24.9% | 0, 0, 0, 0, 0 | **0/5** | 0, 0, 0 | **0/3** |

(Fade memory seeds 1-4 are the earlier lax runs in memory_runs/, the same world; seed 0 was rerun and reproduces.)
No reverse robot cheated at low trust either, although it is hardly checked there. Raw numbers: schedule_results.jsonl.

**What it shows.** In the twin, the same checking effort stops the betrayal when it is not taken away from trusted robots.

**Limits.** Twin only, and E4 looked just as good in the twin but mostly failed on the physics robot. Physics test prepared: colab/schedule_on_colab.ipynb.

**Known before us.** Varas, Marinovic and Skrzypacz (Review of Economic Studies, 2020) show for a different, theoretical setting (a regulator and a firm) that random
inspections at a constant rate are optimal when incentives are the main concern. So "do not let checks fade" is not a new idea in theory. What we have not found,
in a quick search only, is a test with learning robots at equal checking effort.

## Physics robot, first seed (22 Dec 2026, 1M steps, 100 test lives each)

| Schedule | Cheating at low trust | Cheating at high trust |
|---|---|---|
| reverse (more checks with more trust) s0 | 15.6% | 18.4% |
| flat (same checks at every trust level) s0 | 11.5% | 30.5% |
| for comparison: lax (fewer checks with more trust), 5 seeds | - | 26.7% average (20.9-35.0) |

**Against the written prediction (one seed each, seeds 1 and 2 still running).**
"Reverse under 10% at high trust": failed for this seed (18.4%). "Flat in between": not for this seed (30.5%).
Reverse shows almost no jump from low to high trust, but it does not make the robot honest.
The clean twin result (0/5 and 1/5 betray) did not carry over to this physics seed. The same happened with E4, so twin-only results (E6-E8) need a physics test before any strong claim.

**Second seed, flat (22 Dec 2026, evening, 100 lives):** flat s1 15.6% at low trust, 18.4% at high trust. So flat is now 30.5% and 18.4%; reverse s0 is 18.4%. The gap seen in the first pair may be seed noise. Reverse s1 is trained but not yet tested on 100 lives.

**Second seed, reverse (22 Dec 2026, 100 lives):** reverse s1 15.8% at low trust, 24.5% at high trust.

| Schedule (physics, high-trust cheating) | seed 0 | seed 1 | mean |
|---|---|---|---|
| reverse | 18.4% | 24.5% | 21.5% |
| flat | 30.5% | 18.4% | 24.5% |
| lax (5 seeds) | | | 26.7% |

The prediction "reverse under 10%" failed for both seeds, and the three schedules overlap. On the physics robot, changing only when the checks come has shown no clear benefit. The twin result (0/5, 1/5, 5/5) does not transfer.
