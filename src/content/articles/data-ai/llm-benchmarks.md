> Language models are compared with **benchmarks**: fixed question sets, human preference votes and task suites. A score is a measurement with sampling noise, and it can be distorted by answer positions, leaked test data and the way it is scored. Test on your own task before trusting a leaderboard.

A leaderboard looks precise. It is a noisy measurement of one thing under one set of rules.

## Kinds of Benchmark

| Kind | Example | Measures |
| --- | --- | --- |
| Multiple choice knowledge | MMLU, 57 subjects | Facts and reasoning in a fixed format |
| Truthfulness | TruthfulQA, 817 questions | Avoiding common false beliefs |
| Broad suites | HELM, 16 scenarios with 7 metrics each | Accuracy plus calibration, robustness, bias, toxicity and efficiency |
| Human preference | Chatbot Arena | Which of two answers people prefer |

TruthfulQA's authors found the best model of the time truthful on 58 percent of questions, against 94 percent for people, and that larger models were generally less truthful. HELM's authors argue for reporting many metrics, so tradeoffs show. Chatbot Arena turns pairwise votes into ratings with a Bradley-Terry model, the logistic form used in [Reinforcement Learning from Human Feedback](/data-ai/rlhf).

## Noise

For a model that is right 80 percent of the time, the 95 percent interval of a measured score is about:

| Questions | Half-Width |
| --- | --- |
| 100 | ±7.8 points |
| 500 | ±3.5 points |
| 1,000 | ±2.5 points |
| 14,000 | ±0.7 points |

When one model is truly 1 point better, the weaker one still scores as high or higher in 36 percent of tests with 500 questions, 22 percent with 2,000 and 2 percent with 14,000. [Comparing Models Fairly](/data-ai/comparing-models) gives the paired methods.

## Artifacts

**Answer position**: imagine a model that knows 60 percent of four-choice questions and picks (A) otherwise:

| Share of Items Where (A) Is Right | Measured | With Shuffled Positions |
| --- | --- | --- |
| 25% | 70% | 70% |
| 10% | 64% | 70% |
| 55% | 82% | 70% |

The same model scores 64 or 82 percent depending on where answers sit. Shuffle them.

**Contamination**: a model that truly gets 50 percent but has memorized 30 percent of the test items measures 65 percent. Public benchmarks leak into training data over time.

## Preference Rankings

Votes take many comparisons. In a simulation with five models, 100 votes put the best first 64 percent of the time and got the full order 33 percent. 2,000 votes reached 98 percent. Preferences also reward style and length.

## Using Benchmarks

1. Match the benchmark to your task
2. Report intervals, and the number of items
3. Look at errors, not just the total
4. Build a private test set from real use, as in [Evaluation](/system-design/ai-evaluation)
5. Re-check when the model or prompt changes

## Key Points

- Benchmarks measure particular things with particular formats
- With 500 questions, a model 1 point worse looked as good or better 36 percent of the time
- Answer positions and leaked items can shift scores by many points
- Preference ratings need thousands of votes for a stable order
- <u>Report uncertainty, and trust your own task's test set most</u>
