> A **distribution shift** is a change between the data a model was trained on and the data it sees later. It comes in three kinds: the inputs change (covariate shift), the share of outcomes changes (label shift), or the rule linking inputs to outcomes changes (concept shift). Each kind shows up differently in monitoring and needs a different response, and models tend to fail silently when it happens.

Every model in this phase has been tested on later months, because later months differ. [Splitting Data Over Time](/data-ai/time-splits) showed the effect on one subject, and [Error Analysis](/data-ai/error-analysis) found it in the errors. This page names the kinds of change, shows which ones a monitor can see, and says what to do about each.

Rabanser, Günnemann and Lipton, in a study of methods for detecting dataset shift, begin from the observation that machine learning systems tend to fail silently when it occurs.

## Three Kinds

Write the data as inputs x, such as a book's age and condition, and outcomes y, such as its sold price.

| Kind | What Changes | Example in the App |
| --- | --- | --- |
| Covariate shift | The mix of inputs, while the rule from inputs to outcome stays | A semester where many more old books are listed |
| Label shift | How common each outcome is, while each outcome looks the same | Demand rises, so more listings sell within two weeks |
| Concept shift | The rule from inputs to outcome | A new edition arrives and one subject's books sell for 28% less |

The first two change what is asked, and the third changes what the right answer is. Real events are mixtures, and a flood of new sellers can change all three at once, but separating them tells you where to look.

## What Each One Did to Our Models

We trained on months 0 to 17 of a simulated market and tested on months 18 to 23 under three conditions. We used two models: gradient boosted trees, which capture how price depends on age, and a plain linear model on the raw inputs, which can't. Errors are the average gap as a percent of the sold price.

| Test Condition | Trees | Linear Model |
| --- | --- | --- |
| No shift | 8.2% | 23.4% |
| Covariate: older books | 8.6% | 55.3% |
| Concept: one subject drops 28% | 12.7% | 28.2% |

The trees were almost unaffected by covariate shift. The older books were new to the test set but followed the same rule, which the trees had learned from the range of ages they had seen. The linear model had the wrong shape for the rule, a straight line through a curve, and the further a book was from the training range, the worse it did.

<figure class="chart">
<div class="hbars" role="img" aria-label="Linear model error by book age under covariate shift">
<div class="hbar"><span>Age 0 to 2 years</span><span class="track"><span class="fill" style="--w: 10%"></span></span><span class="value">13.6%</span></div>
<div class="hbar"><span>Age 2 to 4</span><span class="track"><span class="fill" style="--w: 16%"></span></span><span class="value">21.4%</span></div>
<div class="hbar"><span>Age 4 to 6</span><span class="track"><span class="fill" style="--w: 40%"></span></span><span class="value">52.4%</span></div>
<div class="hbar peak"><span>Age 6 to 9</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">131.7%</span></div>
</div>
<figcaption>A misspecified model fails first where the new inputs are farthest from its training data</figcaption>
</figure>

So covariate shift is dangerous for models that extrapolate badly, and mild for flexible ones that have seen the range. The concept shift hurt both: trees went from 8.2% to 12.7% overall, but the subject that changed had a 33.7% error against 8% for the other five. More flexible models can't help here, because the world changed and the model has no way to know.

## What a Monitor Can See

Inputs are available the moment a request arrives, and outcomes may take weeks. So monitors start with inputs.

| Signal | Covariate Shift | Concept Shift |
| --- | --- | --- |
| Population stability index (PSI) of book age | 0.61, large | 0.007, none |
| p-value of a Kolmogorov-Smirnov (KS) test on age, where small means different | about 1e-83 | 0.93 |
| Domain classifier: can a model tell old data from new? Score of 0.5 means no | 0.66 | 0.46, about chance |
| Shift in the predicted prices (PSI) | 0.20 | 0.01 |

The PSI compares the share of data in each band between two periods, and a common rule of thumb treats values above about 0.25 as a large change.

The **domain classifier** trains a model to tell training rows from recent rows: if it can, something about the inputs changed. Rabanser and colleagues found that two-sample testing on a reduced version of the data, using pre-trained classifiers for the reduction, performed best of the methods they tried.

The table has a hard lesson. The concept shift left every input signal flat. Age, condition, price and the predictions had the same distribution as before, and one subject's sold prices had moved. Monitoring inputs finds covariate shift and cannot find concept shift. Only the outcomes can, which means comparing predictions with the sold prices as they arrive, sliced by subject as in [Evaluating Beyond Averages](/data-ai/slice-evaluation), and accepting the delay.

## Label Shift Can Be Estimated Without Labels

If only the share of outcomes changes, a trick helps. Lipton, Wang and Smola's black box shift estimation uses a trained classifier and its error rates measured before deployment to estimate the new share of each outcome from the model's predictions alone. It needs the classifier's confusion matrix to be invertible and does not need the classifier to be accurate or calibrated.

We tested it on the question "will this listing sell within two weeks?", where we changed the share of listings that sold while leaving each type of listing alone:

| True Share That Sold | Mean Predicted Probability | Estimated Share, No Labels Used | Brier Score Before and After Correcting |
| --- | --- | --- | --- |
| 20% | 0.45 | 17% | 0.195, 0.115 |
| 40% | 0.53 | 42% | 0.181, 0.162 |
| 58%, as in training | 0.59 | 59% | 0.155, 0.155 |
| 75% | 0.65 | 76% | 0.139, 0.124 |
| 90% | 0.70 | 92% | 0.137, 0.073 |

The model's average probability barely followed the change, since it stayed anchored to what it had learned, while the estimate from predictions alone tracked the true share to within three points. Adjusting the probabilities with the estimate lowered the Brier score, a measure of probability error where lower is better, at every shifted share. The correction assumes only the share changed, which the simulation guarantees and reality seldom does.

## Responding

| Shift | Typical Response |
| --- | --- |
| A data bug upstream, such as a unit change | Fix the pipeline, not the model. This is the first thing to rule out |
| Covariate | Check performance on the new region. Retrain with data from it if it is poor |
| Label | Re-estimate the share and correct the probabilities, or retrain |
| Concept | Retrain on recent data, add a feature that explains the change, or fall back to a rule |

Importance weighting, which counts training examples more when they resemble the new inputs, addresses covariate shift in theory but amplifies noise when the overlap is small. The usual answer is the plainer one: watch, and retrain when the evidence says so, as [Retraining and Continual Learning](/data-ai/continual-learning) discusses. Put the signals in the alerting described in [Monitoring AI Systems in Production](/system-design/ai-monitoring), and keep them cheap enough to run on every batch.

## Key Points

- A shift changes the inputs, the outcome shares, or the rule linking them, and each needs a different response
- Flexible models handled new inputs well here, and a misspecified model failed worst where inputs were farthest from training data
- <u>Input monitors found covariate shift and saw nothing of concept shift, which only outcomes reveal</u>
- A shift in outcome shares can be estimated from predictions alone, with assumptions
- First rule out an upstream data change, then decide whether to correct, retrain or fall back
