> **Experiment tracking** records, for every training run, the code, data, settings, random seed, environment and results, so any result can be found again and reproduced. Without it a team can't say which model is in production or why one run beat another. With it, the noise from random seeds can also be measured instead of mistaken for progress.

By the time a team has tried a dozen models for the price suggestion, memory fails. Which run gave $4.10? Was it trained before or after the data was cleaned? Is the model in the app that one? [Baselines and Heuristics](/data-ai/baselines) said every model has to beat a bar. This page is about keeping the records that make the comparison trustworthy and repeatable.

## What Moves Between Runs

A run's result depends on far more than the model's name:

| Input | If It Isn't Recorded |
| --- | --- |
| Code version | The same script behaves differently after an edit nobody remembers |
| Data version | "The data" changed when someone fixed a typo or added last week's sales |
| Settings | Learning rate, depth and feature list are lost the moment someone edits the file |
| Random seed | Initial weights, shuffling and splits all change |
| Libraries and hardware | A new library version changes a default, and a different chip changes a rounding |
| Metrics, on which test set | A number with no test set attached cannot be compared |

Research conferences have made the same point in their own process. The NeurIPS 2019 reproducibility program had three parts: a code submission policy, a community-wide reproducibility challenge, and a reproducibility checklist for authors. Each part pushes authors to supply items like those in the table.

## What a Record Looks Like

One run, written down, is a short table. This is the record of one of ours.

| Field | Value |
| --- | --- |
| Run | price-mlp-h16-s0 |
| Code | commit hash of the training script |
| Data | listings from months 0 to 4, fingerprint 1bf264c4 |
| Settings | 1 hidden layer of 16 units, learning rate 0.01, 300 epochs |
| Seed | 0 |
| Test set | months 24 to 29, 1,200 listings |
| Result | average error $4.10 |

The data fingerprint is a hash of the label column. We generated the same data twice from the same seed and got 1bf264c4 both times. A different seed gave a70f2798. Two runs with different fingerprints weren't trained on the same data, whatever the file name says, and a fingerprint costs nothing to compute. Tools such as MLflow store records like this automatically, but a spreadsheet with these columns beats having none.

## The Noise Between Seeds

Many learning algorithms start from random values and shuffle data in random order. Running the same code with a different seed gives a different model. We trained two small neural networks, with 8 and with 16 hidden units, on 1,000 listings, each with 20 different seeds, and scored them on the same 1,200 later listings.

| Model | Average Error, Mean of 20 Seeds | Spread Between Seeds | Best and Worst Seed |
| --- | --- | --- | --- |
| 8 hidden units | $4.23 | $0.16 | $4.00 and $4.80 |
| 16 hidden units | $4.16 | $0.10 | $3.97 and $4.37 |

On average the bigger network is better by 7 cents. The spread between seeds, 10 to 16 cents, is larger than that. A team that trained each model once would compare two draws from overlapping ranges. When we picked one run of each at random, the pair named the wrong winner 37.5% of the time, close to a coin flip. Paired by seed, the larger network won only 12 of the 20 runs.

The fix is to repeat. Run several seeds per setting, report the mean and the spread, and call a difference real only when it clearly exceeds the spread.

The same logic applies to data: a different train and test split also moves the score, which is why [Comparing Models Fairly](/data-ai/comparing-models) and [Bootstrap and Resampling](/data-ai/bootstrap) attach an uncertainty to every comparison. Seeds matter even more in reinforcement learning, covered in [Deep Reinforcement Learning](/data-ai/deep-rl), where training is far less stable.

## Making a Run Repeatable

Set every seed that matters. In our check, running the same network with the same seed twice gave the same error to every digit, $4.102447918811743 both times. That is the goal on one machine.

Across machines it is harder. GPUs can sum numbers in different orders, and libraries change defaults between versions, so exact repeats need the same environment. A fixed container image or a recorded list of library versions helps most. Where bit-for-bit repeats are not possible, repeat the run over several seeds and check that the result lies in the expected range.

## A Practical Setup

- Log every run automatically from the training script, so nobody has to remember to
- Store the data fingerprint beside the code commit, and refuse to run on unversioned data
- Keep the metrics and the test set definition together
- Give each run a name that says what changed
- Link the model that ships back to its run, which [Model Registries and Versioning](/data-ai/model-registry) continues

## Key Points

- A result depends on code, data, settings, seed, environment and test set, and all must be recorded
- A data fingerprint tells you whether two runs used the same data
- <u>Seed noise can be larger than the gain being measured, so repeat runs and report the spread</u>
- Same seed on the same environment should reproduce a run exactly
- Log runs automatically, because manual notes get skipped
