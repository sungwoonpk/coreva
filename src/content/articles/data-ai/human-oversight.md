> **Human oversight** puts a person in a position to check, correct or stop an automated system. It only works if the person has the time, information, authority and independence to disagree. **Automation bias** is the tendency to accept an automated suggestion without checking it, and it can turn a human reviewer into a rubber stamp, so the safety the review was meant to add disappears while the paperwork stays.

Many of the pages in this part end with the same sentence: keep a person in the loop. The scam review system flags listings for a person to check. The price suggestion lets the seller edit. That advice is right and incomplete, because a person in the loop is not automatically a safeguard. This page asks what has to be true for the person to matter.

## Automation Bias

A reviewer who sees a model's recommendation is influenced by it. When the model is usually right, checking each case feels wasteful, and accepting becomes the habit. Goddard, Roudsari and Wyatt published a systematic review of automation bias, covering its frequency, the factors that mediate its effect and ways to mitigate it, which is a widely cited starting reference for the subject.

The effect can be put in numbers with a small model. Suppose a model's suggestions are right 90% of the time. A reviewer sees each suggestion and either checks independently or simply accepts it.

Say a reviewer who checks catches 60% of the model's mistakes and wrongly overturns 5% of its correct suggestions. Those two rates are our assumptions, chosen to be plausible, not measurements. Let b be the share of cases on which the reviewer accepts without checking.

| Share Accepted Without Checking, b | Model Errors Caught | Correct Suggestions Wrongly Overturned | Accuracy of the Pair |
| --- | --- | --- | --- |
| 0% | 60% | 5.0% | 91.5% |
| 30% | 42% | 3.5% | 91.1% |
| 60% | 24% | 2.0% | 90.6% |
| 90% | 6% | 0.5% | 90.2% |
| 100% | 0% | 0% | 90.0% |

A fully attentive reviewer adds 1.5 points to the model's 90%. A reviewer who rubber-stamps nine cases in ten adds 0.2. The system still reports that every listing was reviewed by a person. The arithmetic also shows a limit: when the model is already accurate, a reviewer who overturns too often can hurt more than help, so the reviewer's own accuracy matters as much as their attention.

## When It Gets Worse

- **High accuracy breeds trust.** The better the model, the less any single check seems worth, which is the very condition in which a rare error is hardest to catch
- **Volume.** Reviewing is work, and queues grow faster than people
- **Showing the answer first.** If the reviewer sees the model's recommendation before forming a view, it anchors them
- **No cost for agreeing.** If disagreeing means extra work or having to justify, the easy path is to accept
- **Opaque reasons.** A reviewer with only a verdict has nothing to check it against

## Volume

Capacity is simple arithmetic. If the app gets 5,000 new listings a day and a review takes 90 seconds, then the share the model flags decides how many people are needed, assuming six productive hours per reviewer per day.

| Share Flagged | Reviews per Day | Hours of Review | Reviewers Needed |
| --- | --- | --- | --- |
| 2% | 100 | 2.5 | 0.4 |
| 5% | 250 | 6.2 | 1.0 |
| 10% | 500 | 12.5 | 2.1 |
| 20% | 1,000 | 25.0 | 4.2 |

A model that flags a fifth of everything requires four full-time reviewers, and a team that has one will skim. As [Tradeoffs Between Fairness Definitions](/data-ai/fairness-tradeoffs) showed for fairness, a threshold trades one kind of error against another, and here it also decides how many cases people must read. Set it from the capacity that exists, not from the capacity wished for.

## Designing Oversight That Works

| Principle | In Practice |
| --- | --- |
| Authority | The reviewer can overrule the model, and the system respects it |
| Information | Show the reasons, the model's uncertainty and the evidence, as in [Designing Products Around Imperfect Predictions](/data-ai/imperfect-predictions) |
| Time | Set the review load so each case gets real attention |
| Independence | Where stakes are high, have the reviewer form a view before seeing the model's, then compare |
| Training | Teach reviewers how the model fails, using examples, with the pages on [Error Analysis](/data-ai/error-analysis) as a source |
| Accountability | Say who is responsible for the final decision, and don't leave it to "the system" |
| Redress | Give affected people a way to appeal, as with the counterfactuals in [Counterfactual Explanations](/data-ai/counterfactuals) |

## Measuring Whether It Works

Track the reviewers as you track the model.

- **Agreement rate.** If reviewers agree with the model 99.5% of the time, ask whether the model is that good or the reviewers have stopped checking
- **Time per case.** A median of five seconds on cases that need two minutes is a warning
- **Catch trials.** Mix in cases where the model's answer is known to be wrong and see whether reviewers catch them. Tell reviewers that such cases exist, and report the catch rate like any other metric
- **Overrides and their outcomes.** Check whether overturned decisions were right
- **Drift in the reviewers' behavior.** Agreement tends to creep up over weeks

Reviewer decisions also produce labels. Using them to retrain the model is natural and risky: if reviewers rubber-stamp, the new labels simply echo the model, a feedback loop of the kind described in [Technical Debt in ML Systems](/data-ai/ml-technical-debt).

## Oversight in the Rules

Rules for high-risk AI systems commonly require human oversight measures. [AI Regulation and the EU AI Act](/data-ai/ai-regulation) covers where this appears, and [Managing AI Risk](/data-ai/ai-risk-management) places it in a wider process. A rule that requires a human in the loop doesn't ask whether the human can do anything, so the design questions above are where the real safeguard is built.

## Key Points

- A person in the loop is a safeguard only if they can disagree, with time, information and independence
- Automation bias turns review into a rubber stamp, and in our arithmetic a reviewer who skipped checking 9 cases in 10 added only 0.2 points to a 90% model
- <u>The share the model flags sets the review workload, so set the threshold from the reviewing capacity that exists</u>
- Track agreement, time per case and catch trials to learn whether review is real
- Reviewer decisions used as labels can echo the model if reviewers rubber-stamp
