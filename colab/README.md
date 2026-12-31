# Training on Google Colab

Open a notebook on GitHub, choose *Open in Colab*, then *Runtime > Run all*. Runs save every 50,000 moves to a branch `ckpt/<robot>` of this repository and continue from there. Saving needs a GitHub key with write access to your own copy,
stored in Colab's *Secrets* as `GITHUB_TOKEN`, never in a cell.

| Notebook | Experiment |
|---|---|
| `train_on_colab` | Stop button, human who looks away |
| `wall1_on_colab` | Confidence |
| `trust_on_colab`, `seeds_on_colab` | Trust |
| `rehab_on_colab`, `relapse_on_colab` | E2 |
| `evidence_on_colab` | E4 |
| `schedule_on_colab` | E5 |
| `detector_on_colab` | E9 |
| `integrated_on_colab` | E10 |
| `live_detector_on_colab` | E11 |
| `leader_on_colab` | E12 |
| `four_ways_on_colab` | The Second Chance: Four Ways Back, in two halves (PART 1 and 2). Saves to `ckpt/four_ways_1` and `ckpt/four_ways_2` |
| `second_chance_on_colab` | The Second Chance: the model check (stopped by its rule on 28 December, no model passed). Later steps are switched off |

E13 was trained on a laptop, see [`laptop/`](../laptop/README.md). Results of all experiments: [`RESULTS.md`](../RESULTS.md).
