> **Labeling** is attaching the right answer to examples so a model can learn from them. When labels come from people, quality depends on clear guidelines, on measuring how often two labelers agree, and on spending the labeling budget where it teaches the most. Labels are never perfectly right, so the plan has to say how wrong they are allowed to be.

The price model got its labels for free: the sold price is recorded when a book sells. Many useful labels aren't. The app wants to show a condition grade from 1 to 4 for each listing, and nobody has recorded one for the years of old listings. Someone has to read descriptions and photos and decide. This page follows that job from guidelines to budget.

## Why Labelers Disagree

A condition grade sounds objective until two people grade the same book. A cover with a bent corner and a clean inside might be a 3 or a 4.

We simulated 3,000 listings, each with a hidden true wear score, and let simulated labelers see that score with some noise and round it to a grade. The "true" grade is the rounded score, so this tells us how noise behaves and not how real people behave.

| Guideline Quality | Noise of a Labeler | Two Labelers Give the Same Grade | Agreement Beyond Chance |
| --- | --- | --- | --- |
| Vague, "judge the condition" | 0.50 of a grade | 52% | 0.33 |
| Clear, with photo examples for each grade | 0.25 of a grade | 74% | 0.62 |

The second column is the plain share of listings on which two labelers agree. The third is **Cohen's kappa**, which subtracts the agreement that two labelers would reach by chance given how often each grade is used: 1 means perfect agreement and 0 means no better than chance. Kappa is the usual way to report agreement, because raw agreement looks good whenever one grade dominates.

The wording of the guideline moved agreement more than anything else. Writing down what a 3 looks like, with pictures, cost an afternoon and removed about half of the disagreements. Disagreements are not spread evenly: with the clear guideline, 31% of books sat near a grade boundary and a single labeler was wrong on 35% of those, against 11% of the rest.

## More Labelers per Item

When one labeler is not accurate enough, ask several and take the most common answer. This costs money in proportion.

| Labelers per Listing | Accuracy with Vague Guideline | Accuracy with Clear Guideline | Relative Cost |
| --- | --- | --- | --- |
| 1 | 65% | 84% | 1x |
| 3 | 70% | 89% | 3x |
| 5 | 77% | 91% | 5x |

Voting helps and the returns shrink. Five labelers on a vague guideline, at five times the cost, still lose to one labeler on a clear guideline. Fix the guideline first, then add labelers only where it matters. A common middle path is to label everything once and send only the items where two labelers disagree to a third or to an expert for adjudication.

## Labels Are Never Perfect

Even carefully built public datasets contain mistakes. Northcutt, Athalye and Mueller used a method for finding label errors and then had people check the candidates. They estimated an average of at least 3.3% label errors across the test sets of 10 widely used datasets, and at least 6% in the ImageNet validation set. The next page, [Label Noise and Weak Supervision](/data-ai/weak-supervision), looks at what such errors do to a model.

The practical lesson is to measure agreement on a sample, set aside a small set labeled by the most careful people as a gold set, and use it to score both the model and the labelers.

## Spending a Small Budget Well

Labels cost money, so the order in which items are labeled matters. **Active learning** picks the items most useful to label next. Settles's survey of the field describes strategies such as uncertainty sampling, which asks for the label where the current model is least sure, and query by committee, which asks where several models disagree.

We tried uncertainty sampling on a pool of 4,000 simulated examples with a plain classifier, averaged over 30 runs. The best possible accuracy on this data is 86.1%.

| Labels Bought | Accuracy with Random Picks | Accuracy with Uncertainty Sampling |
| --- | --- | --- |
| 20 | 82.0% | 83.1% |
| 40 | 84.5% | 85.4% |
| 80 | 85.5% | 85.8% |
| 320 | 86.0% | 86.1% |

The gain is about one point and fades as labels accumulate. Active learning helps most when labels are expensive and few, and it needs care: the items a model is unsure about include confusing and mislabeled ones, and a labeled set chosen this way no longer represents the real data, so it shouldn't be used as the test set.

## A Labeling Plan

| Step | For the Condition Grade |
| --- | --- |
| Write the guideline with examples | A photo of each grade, and rules for edge cases |
| Pilot on 100 items | Measure kappa, fix the guideline, repeat |
| Label once, adjudicate disagreements | Send items with split votes to an expert |
| Keep a gold set | 200 items graded by two experts and never used for training |
| Monitor over time | Check kappa on a fresh sample each month |

## Key Points

- A label is a decision by a person, so quality has to be measured, not assumed
- Report agreement with kappa, which discounts chance agreement
- <u>A clear guideline with examples beat more labelers on a vague one in our simulation</u>
- Spend extra labels where labelers disagree, and keep a gold set outside training
- Active learning can stretch a small budget, but its labeled set is biased
