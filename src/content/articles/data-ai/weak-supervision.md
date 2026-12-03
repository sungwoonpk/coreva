> **Label noise** is the share of training labels that are wrong. **Weak supervision** goes the other way: it builds training labels on purpose from cheap, imperfect sources such as rules, then estimates how reliable each source is and combines them. Both rest on one fact, that a model can often learn the right pattern from labels that are partly wrong, if the errors are not systematic.

[Labeling Data](/data-ai/labeling) showed that even careful labelers disagree. This page asks what that does to a model, and what to do when careful labels are too expensive to buy at all.

## How Much Noise Hurts

We took a simulated problem with eight inputs and a known answer, flipped a random share of the training labels, and scored the model on clean data. Each cell is an average of ten runs of a plain logistic regression.

| Share of Labels Flipped | 300 Training Examples | 3,000 Training Examples |
| --- | --- | --- |
| 0% | 83.1% | 83.7% |
| 10% | 82.1% | 83.6% |
| 20% | 80.5% | 83.4% |
| 30% | 76.7% | 82.8% |
| 40% | 67.8% | 80.7% |

With 3,000 examples, random mistakes in 20% of the labels cost about a third of a point. The mistakes cancel out: for each wrong label pushing the model one way, others push the other way, and with enough examples the signal wins. With 300 examples, the same 20% costs 2.6 points and 40% costs more than 15. Random noise hurts small data far more than large data.

The model also matters. We repeated the test with gradient boosted trees, which are flexible enough to memorize individual labels:

| Share of Labels Flipped | Trees on 3,000 Examples |
| --- | --- |
| 0% | 81.2% |
| 20% | 76.2% |
| 40% | 60.4% |

The flexible model lost five points at 20% noise, where the plain one lost a third of a point, because it fit the wrong labels. This is the overfitting of [Overfitting and Underfitting](/data-ai/overfitting) with a new cause. A noisy label is exactly the sort of example a model with spare capacity will memorize.

## When Noise Is Not Random

The test above is the friendly case. Real labelers err in patterns: a vague guideline pushes every borderline book to grade 3, or a keyword rule wrongly marks every listing that mentions "highlighting" as damaged. Systematic noise doesn't average out, and the model learns the mistake as if it were the rule. Check where the disagreements are before assuming randomness.

If they pile up in one class or one kind of example, fix the cause and relabel.

## Finding Bad Labels

Northcutt, Jiang and Chuang's **confident learning** finds likely label errors by letting a model judge the labels. Train on the noisy data, predict each example's class on rows the model didn't train on, and flag examples where the model confidently prefers a different class than the given label. We tried a simple version on 3,000 examples with 20% flipped labels, averaged over eight runs.

| Step | Result |
| --- | --- |
| Share of examples flagged | 24.9% |
| Flagged examples that were truly wrong | 53.5% |
| Truly wrong labels that were flagged | 66.8% |
| Trees trained on noisy labels, accuracy | 75.6% |
| Trees trained after dropping flagged examples | 80.4% |
| Trees trained on the true labels | 81.2% |

The filter is rough. About half of what it flags is fine, and a third of the errors escape it. 

Yet dropping the flagged quarter of the data recovered 4.8 of the 5.6 points lost. Flagged items are best sent back to a person, as the authors do when they check candidates by hand. The method assumes the noise depends on the class and not on the example, which our simulation satisfies and real labels may not.

## Making Labels From Rules

Sometimes the problem is not noise but cost: nobody can label 100,000 listings. **Weak supervision** writes small programs called labeling functions, each of which votes on some examples and abstains on the rest. In the textbook app, a function might mark a listing "damaged" when its text mentions "water" or "torn". Each is partial and sometimes wrong.

The Snorkel system of Ratner and colleagues combines them: it estimates each function's accuracy from how often they agree and disagree, without ground truth, then trains a model on the combined labels.

We simulated five functions on 5,000 listings, with coverage and accuracy as follows. The accuracies are our settings, and the estimates are what a simple combiner recovered from agreement alone.

| Function | Votes on | True Accuracy | Estimated Accuracy |
| --- | --- | --- | --- |
| 1 | 50% of listings | 90% | 89% |
| 2 | 40% | 75% | 71% |
| 3 | 30% | 65% | 62% |
| 4 | 60% | 58% | 60% |
| 5 | 20% | 80% | 77% |

The combiner found which functions to trust, using no true labels. A majority vote labeled 76% of the listings and was right on 81% of those. We trained logistic regression on these weak labels and on small hand labeled sets, averaged over ten runs.

| Training Labels | Accuracy on Clean Test Data |
| --- | --- |
| 200 hand labels | 82.7% |
| Weak labels, majority vote | 83.5% |
| Weak labels, weighted by estimated accuracy | 83.5% |
| 1,000 hand labels | 83.5% |
| 5,000 hand labels | 83.7% |

Weak labels, though only 81% correct, trained a model as good as 1,000 hand labels, and for 5,000 listings at no labeling cost. Our problem is easy, so the margins are small. The Snorkel paper reports larger effects on real tasks. It says domain experts built models 2.8 times faster using it than by hand labeling for seven hours, and that predictive performance rose by 45.5 percent on average in that study.

## Limits

- Our functions erred independently. Real rules often share a cause, such as two keyword rules triggered by the same phrase, and a combiner that assumes independence will count that evidence twice
- A small gold set is still needed to measure the final model
- If every function misses the same kind of example, the model never sees it labeled

## Key Points

- Random label noise hurts small datasets and flexible models far more than large ones with simple models
- Systematic noise does not average out, so find where the disagreements are
- A model can flag likely label errors, and a person should check them
- <u>Rules that are each partly wrong can be combined by estimating their accuracy from agreement</u>
- Weak labels can train a good model cheaply, but a small hand labeled set is still needed to test it
