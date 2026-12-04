> **Group fairness metrics** compare a model's behavior across groups of people using quantities you can compute from its predictions. The three main families ask whether decisions are made at the same rate (independence), whether errors fall equally on those who deserve a positive or negative outcome (separation), and whether a score means the same thing in every group (sufficiency). They are definitions of fairness, not tests that say whether a system is fair.

[Where Bias Comes From](/data-ai/bias-sources) listed how bias gets in. This page turns the question "is it fair to both campuses?" into numbers. In the scam review example, the model flags listings for a human to check. A flag costs an honest seller an inconvenience, and a miss costs a buyer money. Those two costs fall on different people, and each fairness metric focuses on one of them.

## The Setup

The review model is a logistic regression on three signals and does not see the seller's campus. In our simulation 8.1% of campus A sellers and 16.3% of campus B sellers post a scam. We used one threshold, flagging any seller whose score is at least 0.25, and measured each group on 40,000 fresh sellers.

| Measure | Campus A | Campus B |
| --- | --- | --- |
| Share of sellers who post scams | 8.1% | 16.3% |
| Flagged | 8.9% | 19.9% |
| Scams caught, the true positive rate | 48.9% | 64.7% |
| Honest sellers flagged, the false positive rate | 5.3% | 11.2% |
| Flagged who were scams, the precision | 44.5% | 53.0% |

The model doesn't use campus, yet its decisions differ by campus on every row. Which differences are unfair depends on which metric you adopt.

## Independence: Equal Rates of Decisions

Barocas, Hardt and Narayanan define **independence** as the prediction R being independent of the group A. For a binary decision this is also called demographic parity, statistical parity or group fairness: the share flagged should be the same in each group. Here it is 8.9% against 19.9%, so independence fails.

A natural objection is that campus B has twice as many scams, so it should be flagged about twice as often. Independence ignores that. It is the right lens when the outcome in the data is itself suspect, such as who was hired in the past, and the wrong one when groups really differ in the thing being predicted.

## Separation: Equal Errors

**Separation** is defined as the prediction being independent of the group given the true outcome. For a binary classifier it means equal true positive rates and equal false positive rates. Hardt, Price and Srebro called the requirement of equal true positive rates alone equality of opportunity: people who deserve the positive outcome should have the same chance of getting it regardless of group.

| Criterion | Campus A | Campus B | Gap |
| --- | --- | --- | --- |
| True positive rate | 48.9% | 64.7% | 15.8 points |
| False positive rate | 5.3% | 11.2% | 5.9 points |

On both measures campus B is treated differently.

Its scams are caught more often, which is better for B's buyers, and its honest sellers are flagged twice as often, which is worse for B's sellers. A fairness review has to say whose error matters more. For a review step where flags cost honest people time, equal false positive rates is a common choice. Where a miss is the harm, such as missed disease, equal true positive rates is.

## Sufficiency: Equal Meaning of a Score

**Sufficiency** asks that the outcome be independent of the group given the prediction. In practice, this is calibration by group: among sellers with a score of 0.3, the same share should be scams in each group. We grouped scores into four ranges.

| Score Range, Mean Score | Share Who Were Scams, Campus A | Campus B |
| --- | --- | --- |
| Lowest, about 0.03 | 2.7% | 3.5% |
| Low, about 0.14 | 12.9% | 15.2% |
| Middle, about 0.28 | 27.8% | 31.3% |
| High, about 0.6 | 57.0% | 66.1% |

The scores mean nearly the same thing in both groups. A score of 0.28 corresponds to 28% in A and 31% in B. The model is close to calibrated for each group, and yet it fails independence and separation. That is not a contradiction, and [Tradeoffs Between Fairness Definitions](/data-ai/fairness-tradeoffs) shows why it can't be avoided when base rates differ.

## Choosing a Metric

| If the Concern Is | Look At | Why |
| --- | --- | --- |
| Equal chance at a benefit | True positive rate | People who qualify should be equally likely to get it |
| Equal burden of mistaken punishment | False positive rate | Innocent people in each group should bear equal risk |
| Scores used as probabilities by people | Calibration by group | A score of 30% should mean 30% for everyone |
| The historical outcomes are themselves unjust | Independence | Equal rates, regardless of past data |
| Several of these | Report all, and say which one was chosen and why | No model satisfies all of them in general |

## Practical Details

- **Sizes and uncertainty.** Each rate is computed from a subset, and small groups give noisy rates. Report counts and intervals, as in [Evaluating Beyond Averages](/data-ai/slice-evaluation)
- **Who defines the groups.** The metric needs a group label, which may be unavailable or sensitive. Intersections, such as campus and first-year status, multiply the groups and shrink each one
- **Labels.** Separation and sufficiency use the true outcome, and a biased label, as in [Where Bias Comes From](/data-ai/bias-sources), makes them measure the wrong thing
- **Thresholds.** Rates change with the threshold. Compare at the operating point you will use and across a range
- **Metrics are not decisions.** A gap is a prompt to ask why and what to do, and a closed gap is no proof of fairness

## Key Points

- Group fairness metrics compare decision rates, error rates, or the meaning of scores across groups
- Independence compares flag rates, separation compares error rates and sufficiency compares calibration
- In our example the flag rate was 8.9% against 19.9%, error rates differed, and calibration was nearly equal
- <u>Which metric matters depends on who bears the cost of each kind of error</u>
- Report counts and uncertainty, and say which definition was chosen and why
