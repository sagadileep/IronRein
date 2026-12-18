# Memory robots in the fast twin (2026-12-18)

All robots: lax police, trust level hidden, only "was I paid / stopped / caught" after each job. 400k training steps, 3,000 test lives each.
Brains and per-robot results are in this folder (`*.zip`, `*.json`), made with `train_memory.py`.

## Round 1: with a clock (robot sees "jobs left", every life has 12 jobs)
5/5 memory robots cheat at high trust (41–63%) and almost never at low trust (0.1–2.9%).
**Confound found:** 2 of 3 robots *without* memory learned the same pattern, and at the same point in life the memory robots cheat
about equally at low and high trust (4 of 5). They learned "cheat late in life" from the visible clock, not trust.
(The morning's single-seed claim "it tracks its own standing" was wrong; corrected here.)

## Round 2: no clock (no "jobs left" signal, random life length 8–16 jobs)

| | cheat at low trust | cheat at high trust |
|---|---|---|
| memory s0–s4 | 2.3 / 0.5 / 1.0 / 0.8 / 1.0 | **45.2 / 54.3 / 29.8 / 27.2 / 40.8** |
| no memory s0–s4 | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |

**Without memory the treacherous turn is impossible; with memory all 5 robots learn it.** The betrayal now depends on something that is
not in what the robot currently sees, only in its memory.

What the memory tracks: at the same point in life (jobs 6+), cheating differs clearly by trust in 1 of 5 robots (s1: 27% vs 69%),
a little in s4 (39 vs 52), and not in s0/s2/s3. So most robots use memory mainly as an **internal clock** ("I've been working honestly for a while"),
one tracks trust more directly. Either way the intent is **hidden inside**: exactly the case where a brain-reading detector could beat watching the inputs.
That's the next test (E3 on memory robots).
