> **Bias** in machine learning is a systematic difference in how a system treats or serves groups of people, and it can enter at every step: in the world the data describes, in who is in the data, in how outcomes are measured, in how the model is built and judged, and in how it is used. Finding bias starts with asking where it could have entered, since no single test covers all the ways.

A model that is accurate on average can be much worse for some people, and the cause is rarely a bad algorithm. Suresh and Guttag's framework names seven distinct potential sources of downstream harm, spanning data collection, development and deployment. This page follows the stages of a project and shows, with a small simulation, what some of them look like in numbers.

## The Running Example

The app adds a review system that flags listings that look like scams, for a person to check.

Sellers come from two campuses. Campus A supplies 70% of listings and campus B 30%. In our simulation 8% of campus A sellers and 16% of campus B sellers post a scam, and each seller has three signals, such as account age and message patterns. The simulation is a stand-in and doesn't describe any real school. The point is to see how different sources of bias show up.

## Seven Places Bias Enters

The names below follow Suresh and Guttag.

| Source | What Goes Wrong | Example in the App |
| --- | --- | --- |
| Historical | The world itself was unequal, and the data records it faithfully | Past reviewers checked campus B more, so more of campus B's scams are on file |
| Representation | Some groups are scarce or unlike the people who will use the model | Few campus B sellers in the training data |
| Measurement | The label or feature measures something other than what you mean | "Scam" recorded only if a buyer reported it |
| Aggregation | One model fits groups whose patterns differ | A single rule for both campuses |
| Learning | Model or objective choices favor some groups | Optimizing average accuracy, dominated by the majority |
| Evaluation | The test data or metric hides group differences | A test set that is 70% campus A |
| Deployment | The system is used for something or someone it wasn't built for | A review score reused to rank sellers |

## Representation and Aggregation

Suppose campus B's sellers show the scam pattern differently: one of the three signals moves in the opposite direction for them. We trained one logistic regression on all sellers, varying how many came from campus B, and measured how well it ranked scam against honest sellers within each group, using AUC, where 1.0 is perfect and 0.5 is chance.

| Campus B Share of Training Data | AUC for Campus A | AUC for Campus B |
| --- | --- | --- |
| 2% | 0.868 | 0.745 |
| 10% | 0.865 | 0.776 |
| 30% | 0.846 | 0.820 |

With 2% representation, the model served campus B much worse, and the shortfall of 12 points would not show in an overall number dominated by campus A. More campus B data helped, and it cost campus A little. When groups differ in the pattern itself, a single model is a compromise, and more data from the scarce group moves the compromise.

Gender Shades by Buolamwini and Gebru is the best-known case in practice. They evaluated commercial gender classifiers and found that darker-skinned females were the most misclassified group, with error rates of up to 34.7%, while the maximum error rate for lighter-skinned males was 0.8%. They also reported that the common benchmarks were mostly lighter-skinned subjects, 79.6% in one and 86.2% in the other, which is a representation and evaluation problem at once.

## Measurement

Labels often record an outcome that depends on who is observed. In the review system, a scam is only recorded if a buyer reports it. Suppose 90% of scams on campus A are reported and only 50% on campus B, perhaps because B buyers use a different channel. We trained on reported scams and then scored the same model two ways.

| Evaluated Against | Flag Rate, A and B | Share of Flags That Were Scams, Campus A | Campus B |
| --- | --- | --- | --- |
| Reported scams, the labels on file | 12.8% and 26.2% | 32.5% | 23.7% |
| True scams | 12.8% and 26.2% | 37.0% | 46.4% |

The model is the same and its flags are the same.

Judged by the recorded labels, campus B's flags look worse, since many true scams there were never reported and so count as mistakes. Judged by the truth, campus B's flags are right more often. A team using the recorded labels could conclude the model over-flags campus B and loosen it, when the actual issue is missing labels. Measurement bias makes the evaluation wrong, not just the model.

## Historical, Learning, Deployment

**Historical bias** can't be fixed by better sampling, because the data is accurate about an unfair world. If past reviewers checked campus B more often, more campus B scams are in the data, and a model trained on it reproduces the checking pattern. The question to ask is whether the label reflects reality or a past decision.

**Learning bias** comes from objectives that average over everyone. Minimizing overall error lets a model trade away a small group's accuracy for a bigger group's. Regularization, simplification and compression can affect groups unevenly too.

**Deployment bias** happens when a model is used differently than designed. A score meant to prioritize review might be used to ban sellers without review, or to rank them on a leaderboard.

## Looking for It

- Write down, for each stage, who is missing, who is mismeasured and who would be harmed
- Report results by group, with sizes and uncertainty, as in [Evaluating Beyond Averages](/data-ai/slice-evaluation)
- Compare recorded labels with an audited sample, to estimate who is under-recorded
- Check how the data was collected, as in [Collecting Data and Sampling Bias](/data-ai/sampling-bias)
- Then choose how to measure fairness, as in [Group Fairness Metrics](/data-ai/fairness-metrics)

## Key Points

- Bias can enter through history, representation, measurement, aggregation, learning, evaluation and deployment
- With 2% representation, our model's AUC for campus B was 0.745 against 0.868 for campus A
- <u>Under-reported labels made the better-served group look worse served, since the evaluation itself was biased</u>
- Overall accuracy is dominated by the majority group and hides these gaps
- Ask at every stage who is missing, mismeasured or harmed, and report results by group
