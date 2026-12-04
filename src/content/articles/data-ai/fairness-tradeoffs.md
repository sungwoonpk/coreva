> The common fairness definitions cannot all hold at once when groups differ in how often the outcome occurs. Chouldechova and, separately, Kleinberg, Mullainathan and Raghavan proved this: a score that is equally well calibrated in every group must give unequal error rates, and equalizing error rates makes the score mean different things in different groups. So fairness always involves choosing which definition to satisfy, and what you give up.

[Group Fairness Metrics](/data-ai/fairness-metrics) ended with an apparent puzzle. The review model's scores were close to calibrated in both campuses, and its false positive rate was still twice as high for campus B. This page explains why that was no accident and shows what each fix costs.

## Why They Collide

The result is a piece of arithmetic. For one group, write p for the share of scams, TPR for the share of scams flagged, FPR for the share of honest sellers flagged and PPV for the share of flags that are scams. Counting the flagged sellers two ways gives an identity:

FPR = p / (1 − p) × (1 − PPV) / PPV × TPR

We checked it with our numbers.

| Group | p | PPV | TPR | Predicted FPR | Measured FPR |
| --- | --- | --- | --- | --- | --- |
| Campus A | 0.081 | 0.445 | 0.489 | 0.054 | 0.053 |
| Campus B | 0.163 | 0.530 | 0.647 | 0.112 | 0.112 |

The identity holds in any group.

Now suppose we want the two groups to have the same PPV, which is a calibration-like requirement, and the same TPR.

The identity then forces FPR to be proportional to p / (1 − p). If the share of scams differs between campuses, the false positive rates must too. Chouldechova demonstrated that the criteria cannot all be simultaneously satisfied when prevalence differs across groups, and that disparate impact can arise when an instrument fails to satisfy error rate balance.

Kleinberg and colleagues proved a related result for risk scores: except in highly constrained special cases, no method can satisfy their three conditions together, calibration within groups and balance for the positive and the negative class. The special cases are perfect prediction and equal base rates.

So in the review system, with 8% and 16% scam rates, a calibrated model must make unequal errors. That is a fact about the data, not a flaw in the model or the training.

## Choosing Your Equalities

We took the same model and set a different threshold for each campus, each time forcing one measure to be equal, and watched what moved.

| Rule | Campus A | Campus B |
| --- | --- | --- |
| One threshold of 0.25 | Flagged 8.9%, TPR 48.9%, FPR 5.3%, PPV 44.5% | Flagged 19.9%, TPR 64.7%, FPR 11.2%, PPV 53.0% |
| Equal true positive rate, 70% | Flagged 20.4%, FPR 16.0%, PPV 27.9% | Flagged 23.0%, FPR 13.8%, PPV 49.8% |
| Equal false positive rate, 10% | Flagged 14.0%, TPR 61.0%, PPV 35.1% | Flagged 18.6%, TPR 62.9%, PPV 54.9% |
| Equal flag rate, 15% | TPR 62.7%, FPR 11.0%, PPV 33.5% | TPR 56.0%, FPR 7.0%, PPV 61.0% |

Whatever we equalize, something else moves apart.

Equalizing the false positive rate leaves true positive rates almost equal, 61.0% and 62.9%, but a flag now means a scam 35% of the time for campus A and 55% for campus B.

A seller who is flagged on campus A is more likely to be innocent than one on campus B. Equalizing the flag rate pushes campus A's flags to catch 62.7% of scams and campus B's to catch 56.0%, so B's buyers are protected less.

Every row is a legitimate answer to some version of "fair". No row is the right answer to all of them.

## The Price of a Constraint

Constraints cost accuracy, and the amount depends on the data. Using the fairlearn library's post-processing, which picks group-specific, partly randomized thresholds, we scored each approach on a cost that counts a missed scam as five times a wrong flag, per seller reviewed.

| Approach | Gap in True Positive Rates | Gap in False Positive Rates | Gap in Flag Rates | Cost |
| --- | --- | --- | --- | --- |
| One cost-optimal threshold | 16.4 points | 8.2 points | 13.7 points | 0.276 |
| Equalized odds, group thresholds | 3.2 points | 0.2 points | 4.9 points | 0.308 |
| Demographic parity, group thresholds | 2.6 points | 4.5 points | 0.4 points | 0.316 |

Making both error rates nearly equal cost 12% in expected harm, and making flag rates equal cost 15%. The fairness gain is real and so is the price, and whoever owns the product should see both numbers. A small cost for a large reduction in a harmful gap may be an easy yes. A large cost for a small change is a conversation.

## Other Tensions

- **Individual and group fairness.** Equalizing group statistics can treat similar individuals differently, such as applying different thresholds to two sellers with the same score
- **Using the group label.** Group thresholds need the group attribute at decision time, which may be illegal, undesirable or unavailable. Without it, one can only equalize through the model itself
- **Fairness over time.** Decisions change the groups' future, as when more flags reduce the trust of campus B sellers and change who sells. A fair snapshot may not be a fair system
- **Intersections.** A model fair for campus and for first-year status separately can be unfair to first-year sellers on campus B

## A Procedure

1. Decide who is affected by each kind of error and write down which is worse
2. Choose the metric, or a small set, that matches that harm
3. Measure all of them anyway, with uncertainty
4. Compare the options and their costs, as in the tables above
5. Record the choice and its reasons, in a model card as in [Model Cards and Datasheets](/data-ai/documentation)
6. Revisit when the data, groups or use change

## Key Points

- With different base rates, a calibrated score must have unequal error rates, which is a theorem and not a model defect
- Equalizing one measure moves another: in our tests equal false positive rates left a flag meaning a scam 35% of the time for campus A and 55% for campus B
- <u>Equalizing both error rates cost 12% in expected harm in our example, so a fairness choice has a visible price</u>
- Choose the definition that matches whose error does the most harm, and record why
- Decisions that change the groups over time need monitoring beyond one snapshot
