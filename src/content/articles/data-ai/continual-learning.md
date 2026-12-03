> A deployed model gets stale because the world moves, so it has to be updated. **Retraining** fits a fresh model from stored data on a schedule or a trigger. **Continual learning** updates one model as new data arrives, which is cheaper but risks **catastrophic forgetting**, where learning the new erases the old. The choices are how often, on how much history, and with what safeguards.

A model that scores well at release will not keep scoring that way. [Data Distribution Shifts](/data-ai/distribution-shift) described how the world drifts, and [Automating Training and Release](/data-ai/mlops-automation) built the pipeline that can respond. This page asks the question that pipeline needs answered: when to retrain, and on what.

## A Simulated Three Years

We simulated 36 months of textbook listings with ordinary seasonal swings and two market events: in month 18 one subject lost 28% of its value, and in month 30 another lost 30%. From month 12 on, each month a strategy produced a model using only data from earlier months, and we scored it on that month's listings. We assumed sold prices are known immediately, which flatters every strategy because real labels arrive late.

| Strategy | Retrains in 24 Months | Average Error, Months 12 to 17 | Months 18 to 29 | Months 30 to 35 | All 24 Months |
| --- | --- | --- | --- | --- | --- |
| Never retrain | 0 | $2.73 | $3.74 | $4.59 | $3.70 |
| Every 6 months, all history | 4 | $2.73 | $3.41 | $3.93 | $3.37 |
| Monthly, all history | 24 | $2.72 | $3.32 | $3.85 | $3.30 |
| Retrain when last month's error is 25% above baseline, on the last 12 months | 5 | $2.73 | $3.23 | $3.41 | $3.15 |
| Monthly, last 6 months only | 24 | $2.76 | $2.97 | $3.29 | $3.00 |
| Monthly, all history with recent months weighted more | 24 | $2.67 | $2.98 | $3.37 | $3.00 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Average error over 24 months for six retraining strategies">
<div class="hbar"><span>Never retrain</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">$3.70</span></div>
<div class="hbar"><span>Every 6 months</span><span class="track"><span class="fill" style="--w: 91%"></span></span><span class="value">$3.37</span></div>
<div class="hbar"><span>Monthly, all history</span><span class="track"><span class="fill" style="--w: 89%"></span></span><span class="value">$3.30</span></div>
<div class="hbar"><span>Triggered, last 12 months</span><span class="track"><span class="fill" style="--w: 85%"></span></span><span class="value">$3.15</span></div>
<div class="hbar peak"><span>Monthly, last 6 months</span><span class="track"><span class="fill" style="--w: 81%"></span></span><span class="value">$3.00</span></div>
<div class="hbar peak"><span>Monthly, recency weighted</span><span class="track"><span class="fill" style="--w: 81%"></span></span><span class="value">$3.00</span></div>
</div>
<figcaption>Average error over months 12 to 35. Fresh data helped more than a lot of old data</figcaption>
</figure>

Four things stand out:

- **Before the events, nothing mattered.** In months 12 to 17 every strategy scored about $2.70, so retraining only pays when the world changes
- **A frozen model decays.** Its error rose by $1.86 from the first period to the last
- **How often matters less than on what.** Retraining monthly on all history ($3.30) barely beat retraining every six months ($3.37). Old data from before the events kept pulling the model back toward the old prices
- **A shorter memory or weighting recent data won.** Both ended at $3.00, and the windowed model needed no extra machinery

The triggered strategy reached $3.15 with five retrains, about a fifth of the work of the monthly ones. It waited for a measured loss before acting, and so it paid the loss for a month each time. Triggers cost less and react later. It also trained on a 12 month window, which helps on its own, so part of its edge over the third row comes from that.

## Choosing a Window

A short window forgets old patterns, such as last year's seasonal cycle, and has less data to learn from. A long one holds on to patterns that no longer apply. Two common compromises are a window long enough to cover a full seasonal cycle, and a long history with exponentially smaller weights for older rows, as in the last row.

Which is better depends on how fast the world moves compared with how much data you have, and the only way to know is to simulate on your own history, as we did here, by replaying the past one month at a time.

## When to Retrain

| Trigger | Good For | Weakness |
| --- | --- | --- |
| A schedule | Predictable cost and simple operations | Retrains when nothing changed, waits when something did |
| New data volume | Steady data growth | Ignores whether the world changed |
| Falling live performance | Reacting to real loss | Needs outcomes, which arrive late |
| Input drift alerts | Early warning, with no labels | Misses concept shift, as the last page showed |
| A known event | A new edition wave, a policy change | Needs someone to notice |

Most teams combine a schedule, as the floor, with performance and drift alerts that can pull a retrain forward.

## Updating Instead of Retraining

Some models can learn from each new batch of data without starting over. Such an **online** or **continual** update is cheap and fast, and for very large models retraining from scratch may be impractical. The risk is that gradient updates on new data alone move the weights away from what served the old data.

We tested this on a small neural network that had learned the price rule for three subjects and then received data only for the other three. The error is average dollars on later listings.

| How the Network Was Updated | Error on the Old Subjects | Error on the New Subjects |
| --- | --- | --- |
| Trained on old subjects only | $3.31 | $19.47 |
| Then trained on new subjects only | $4.87 | $3.12 |
| Then trained on new subjects plus 10% of old examples replayed | $3.96 | $3.46 |
| Trained on everything together | $3.52 | $3.47 |

The new subjects were learned, and the old ones got 47% worse. This is catastrophic forgetting in a small form.

Mixing in a tenth of the old examples, known as **replay**, recovered most of the loss for a small cost on the new subjects, and training on everything together was best overall. With data on hand, joint retraining is the simple, strong option. Continual methods earn their keep when old data can't be kept, as with privacy limits, or can't be retrained at the required size.

## Safeguards

- **Gate every update.** A retrained model goes through the same promotion checks as a new one, since automatic retraining raises the chance of a bad release
- **Check slices.** A model that learned the new can lose the old, as the table shows
- **Watch for feedback loops.** If the model's suggestions shape the prices it later learns from, retraining reinforces its own habits, as [Technical Debt in ML Systems](/data-ai/ml-technical-debt) explains
- **Keep the last good model ready** to roll back, as in [Model Registries and Versioning](/data-ai/model-registry)
- **Account for label delay.** A sale takes weeks, so a month's model learns from months ago, which the simulation did not charge us for

## Key Points

- A model decays only when the world changes, so retraining helps most after an event
- In our simulation recent data beat a lot of old data, and retraining monthly on all history barely beat retraining every six months
- <u>Triggered retraining used about a fifth of the retrains of monthly retraining and still beat monthly retraining on all history</u>
- Updating a model on new data alone causes forgetting, and replaying a little old data recovers most of it
- Gate each retrained model like any other release
