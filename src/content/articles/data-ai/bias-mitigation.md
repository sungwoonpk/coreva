> **Bias mitigation** changes the data, the training or the decisions so that a chosen fairness measure improves. Pre-processing fixes the training data, in-processing adds the goal to training, and post-processing adjusts the model's outputs. Each can reduce a gap, none removes its cause, and the one that works best is often the least technical: fixing the data and the labels.

[Tradeoffs Between Fairness Definitions](/data-ai/fairness-tradeoffs) showed that you must pick which gap to close and accept a cost. Having picked, the team needs a way to close it. This page tries the standard methods on the review model, reports what each did and where each failed, and ends with the fixes that come before any algorithm.

## The Baseline

The review model flags suspicious listings. For these tests the goal is equalized odds: equal true positive rates and equal false positive rates across the two campuses. With a single cost-optimal threshold, where a missed scam counts five times a wrong flag, the model had gaps between campus A and campus B of:

- 16.4 points in true positive rate
- 8.2 points in false positive rate
- 13.7 points in flag rate

Its expected cost was 0.276 per seller reviewed. Those numbers set the bar.

## Pre-Processing: Fix the Training Data

One classic method is **reweighing**: give each training example a weight so that, in the weighted data, group and label are statistically independent. Examples from the group-and-label combinations that are rarer than independence would predict count for more, and the others count for less.

| Approach | Gap in True Positive Rates | Gap in False Positive Rates | Cost |
| --- | --- | --- | --- |
| Baseline | 16.4 points | 8.2 points | 0.276 |
| Reweighing, then one threshold | 15.6 points | 8.6 points | 0.276 |

Reweighing barely moved anything here. The model never saw the campus as an input, and its different error rates came from the signals themselves, which are shifted for campus B, and from the different scam rates. Reweighing changes how the training data counts campus, which doesn't touch those.

This result is a reminder that a method is a tool for a particular cause. If the cause is a label that records past discrimination, reweighing and relabeling can help. If the cause is differing base rates, it can't.

## Post-Processing: Adjust the Decisions

Hardt, Price and Srebro showed how to optimally adjust any learned predictor to satisfy equality of opportunity or equalized odds. It treats the model as a black box and chooses a threshold for each group, sometimes randomizing between two thresholds. We used the fairlearn library's implementation.

| Approach | Gap in True Positive Rates | Gap in False Positive Rates | Gap in Flag Rates | Cost |
| --- | --- | --- | --- | --- |
| Baseline | 16.4 points | 8.2 points | 13.7 points | 0.276 |
| Equalized odds | 3.2 points | 0.2 points | 4.9 points | 0.308 |
| Demographic parity | 2.6 points | 4.5 points | 0.4 points | 0.316 |

It worked as designed. Equalized odds nearly eliminated both error gaps, and demographic parity nearly eliminated the flag rate gap, each at a cost increase of 12 to 15%. It also needs the group label when decisions are made, which may be unlawful or unavailable, and the randomized thresholds mean two identical sellers can get different outcomes, which is hard to explain to a seller.

## In-Processing: Fairness During Training

Agarwal and colleagues' reductions approach reduces fair classification to a sequence of cost-sensitive classification problems, which lets any standard learner be used with a fairness constraint.

We ran it with default settings on the review task. It flagged only 2 to 5% of sellers and had a cost of 0.444, because its default objective is accuracy and not our five-to-one cost, so the run isn't comparable and we don't count it as a result. Fitting the method's objective to the product's real costs is part of using it, and a team applying any such tool has to do that work.

Other in-processing methods add a penalty to the loss for a gap, or train an adversary that tries to guess the group from the model's internal representation. They need more tuning than post-processing and can give a single model without group labels at decision time, which post-processing can't.

## The Fixes That Come First

A large gain in our tests came without any fairness algorithm. In [Where Bias Comes From](/data-ai/bias-sources), raising campus B's share of the training data from 2% to 30% raised its AUC from 0.745 to 0.820 and cost campus A little. That is the same family of intervention as better labels, better coverage and better features.

| Cause | First Fix |
| --- | --- |
| A group is scarce in the data | Collect more, from the right places, or oversample carefully |
| Labels under-record one group | Audit a sample, correct the labels or the measurement, as in [Labeling Data](/data-ai/labeling) |
| Inputs work worse for some groups | Add or replace the inputs |
| One model can't fit different patterns | Evaluate separately, and consider group-specific models if allowed |
| The training objective averages over everyone | Weight the objective toward the harm that matters |
| Historical decisions are in the labels | Use a different target, or accept that the data can't answer the question |

## Checking That It Worked

- Measure the chosen metric on fresh data that was not used to tune the method
- Check the other metrics, since fixing one can worsen another
- Check subgroups and intersections, not only the groups you equalized
- Compare the accuracy cost for each group, since averages can hide who pays
- Document the method, the data and the result, as in [Model Cards and Datasheets](/data-ai/documentation)
- Monitor in use, since groups and base rates shift, as in [Data Distribution Shifts](/data-ai/distribution-shift)

Mitigation changes a number. Whether people are treated fairly depends on how the system is used, who can appeal, and what happens to someone who is flagged, which [Human Oversight and Automation Bias](/data-ai/human-oversight) takes up.

## Key Points

- Pre-processing changes the data, in-processing changes training and post-processing changes the outputs
- Reweighing did almost nothing here, since the gaps came from signals and base rates, which it doesn't touch
- <u>Post-processing closed both error gaps to under 4 points at a 12% cost, but it needs the group label at decision time</u>
- Fixing representation and labels often beats any algorithm
- Test on fresh data, check the other metrics and subgroups, and keep monitoring
