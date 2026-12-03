> A **time split** trains on the past and tests on the future, the way the model will actually be used. A random split mixes past and future together, so the model is tested on days it has effectively already seen. When data drifts, the random score is too hopeful, and only a split that respects time says how the model will do next semester.

[Training, Validation and Test Sets](/data-ai/train-val-test) said to hold data out and shuffle before splitting, and that is the right default for data whose examples are independent. Textbook sales are not. Prices follow the semester, a subject loses value when a new edition arrives, and last year's listings differ from this year's. The model will always be asked about tomorrow, so the test should ask the same.

## Random Versus Time

We simulated 24 months of listings, 4,800 in all, with one market event: in month 18 a subject loses about a quarter of its value because a new edition arrives. The same gradient boosted model was scored two ways on the same data.

| Split | Training Data | Test Data | Average Error |
| --- | --- | --- | --- |
| Random, 75% and 25% | Listings from all 24 months | Listings from all 24 months | $2.90 |
| By time | Months 0 to 17 | Months 18 to 23 | $3.76 |

The random split looked 23% better than the time split on the same model and the same data. Its test listings were surrounded by training listings from the same weeks, so the model had seen the event and could remember it.

The time split trained on months before it, and so met the event for the first time during the test. That is exactly what will happen in the app on the first day of a new edition.

Run the random split eight times and the average error varies by only $0.09, so this is not noise. It is a different question being answered, and only one version matches the product.

## Where the Error Went

The time split's error fell mostly on one subject. For each subject in months 18 to 23:

| Subject | Average Error | Average Prediction Minus Sold Price |
| --- | --- | --- |
| The one that lost value | $7.69 | +$7.69 |
| The five others | $2.33 to $3.45 | −$1.08 to −$2.31 |

The model suggested prices $7.69 too high on average for the subject whose market had just dropped, and all of its error is that bias. Sellers who followed it would have waited longer to sell. A random split averages this away. A time split puts the dropped subject in the report, which is where someone can act on it, as in [Evaluating Beyond Averages](/data-ai/slice-evaluation).

## The Shape of a Time Split

<figure class="diagram">
<div class="flow">
<div class="node">Training: months before the cutoff</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Gap, if labels arrive late</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Validation: next months</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Test: latest months</div>
</div>
<figcaption>Every set is later than the one before it, and the test set is touched once</figcaption>
</figure>

Three details matter:

- **The gap.** A listing created on the last day of the training period may not have sold yet. If its label is only known after the cutoff, using it puts information from the future into training. Drop listings whose outcome arrives after the cutoff, or leave a gap equal to the delay
- **Features from the future.** A seller's "total sales so far" must be computed as of each listing's date, as in [Serving Data to Analysts, Models and Applications](/data-ai/serving-data)
- **The same rule for choosing settings.** Tuning on a random validation set and testing on time brings the problem back, so validation must also come after training

## Walking Forward

One cutoff is one sample. A **walk-forward** or rolling evaluation repeats the split at several cutoffs, always training on everything before and testing on the next six months:

| Test Months | Training Months | Average Error |
| --- | --- | --- |
| 12 to 17 | 0 to 11 | $2.80 |
| 18 to 23 | 0 to 17 | $3.76 |
| 24 to 29 | 0 to 23 | $3.24 |
| 30 to 35 | 0 to 29 | $3.18 |

This run used 36 months of the same simulation, and its first 24 months are the data above. 

The error isn't constant, and the worst fold is the one right after the event. A single number would have hidden that pattern. The spread across folds is itself a result: it says how much the error moves from period to period, and so how much monitoring and retraining the app will need, as in [Data Distribution Shifts](/data-ai/distribution-shift).

## How Much History to Train On

When the world changes, old examples can mislead. We repeated the time split using only the most recent months before month 18:

| Training Window | Average Error on Months 18 to 23 |
| --- | --- |
| Last 3 months | $3.84 |
| Last 6 months | $3.80 |
| Last 12 months | $3.79 |
| All 18 months | $3.76 |

In this simulation a shorter window did not help, because the shift appeared only after the training window ended and no amount of older data could have shown it. A window helps after a change has been seen, not before, which [Retraining and Continual Learning](/data-ai/continual-learning) tests directly.

## When a Random Split Is Fine

Random splits remain right when examples are independent and the future looks like the past, such as classifying photos of fixed objects. A related trap applies when examples belong to groups, such as many listings from one seller. Split by seller so no seller's listings appear on both sides. Ask what the model will see in use, and make the split look like that.

## Key Points

- A model is used on the future, so it should be tested on the future
- In our simulation a random split gave $2.90 error and a time split gave $3.76 on the same model
- <u>The error of a time split pointed to the one subject whose market had changed, which a random split hides</u>
- Drop or gap listings whose labels arrive after the cutoff, and compute features as of each date
- Walk forward through several cutoffs to see how much the error moves over time
