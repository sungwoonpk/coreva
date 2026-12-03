> **MLOps automation** turns the steps from new data to a running model into a pipeline that runs without someone typing commands: check the data, train, evaluate, compare with production, register, release gradually and watch. The automation is only as safe as its **gates**, the checks that decide whether a step may continue, because an automated pipeline can ship a worse model faster than a person would.

For the first release of the price suggestion, one person ran a notebook, picked the best model and handed a file to an engineer. That works once. By the third semester the data changes, the notebook needs a rerun, nobody remembers the settings, and the engineer is on another project. Automation replaces the memory and the hand-offs with a pipeline, as [Experiment Tracking and Reproducibility](/data-ai/experiment-tracking) and [Model Registries and Versioning](/data-ai/model-registry) prepared for.

## The Pipeline

<figure class="diagram">
<div class="flow">
<div class="node">Trigger: schedule, new data, alert</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Gate 1: validate the data</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Train</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Gate 2: beat production</div>
</div>
<div class="flow">
<div class="node">Register the version</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Canary release</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Gate 3: live checks</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Full release or rollback</div>
</div>
<figcaption>The highlighted steps decide whether the pipeline continues</figcaption>
</figure>

Each stage should be a step that can be rerun on its own, produces a recorded output and doesn't depend on someone's laptop. A workflow engine, as in [Workflow Engines](/system-design/workflow-engines), runs the steps in order, retries failures and keeps the history. Steps should be safe to repeat, since pipelines are retried, as in [Idempotency and Safe Retries](/system-design/idempotency).

## Levels of Automation

| Level | What It Looks Like | Risk |
| --- | --- | --- |
| Manual | Notebooks, a person copies the model | Not repeatable, and depends on one person |
| Scripted training | One command trains and saves a model | Release is still manual |
| Automated pipeline | Retrains on a trigger and registers a version, with gates | A bad gate ships a bad model |
| Automated release | Also promotes, canaries and rolls back on its own | Mistakes spread before anyone looks |

Most teams should climb one step at a time and stop where the cost of the next step is more than the cost of doing it by hand. A model retrained once a year doesn't need an automated release.

## What Triggers a Run

- **A schedule**, such as weekly, which is simple and predictable
- **New data**, such as a month of sales landing in the warehouse
- **A performance alert**, when live error rises, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring)
- **A drift alert**, when inputs change, as in [Data Distribution Shifts](/data-ai/distribution-shift)
- **A person**, since manual starts never go away

## Gate 1: The Data

The most common cause of a bad model is bad data, so the pipeline's first step checks it. Typical checks are the schema, ranges and missing rates, and how far the distribution is from the previous run. [Testing and Monitoring Data Quality](/data-ai/data-quality-checks) and [Data Contracts and Schema Changes](/data-ai/data-contracts) cover these. If a price column suddenly arrives in cents, the pipeline should stop, not train.

## Gate 2: Beat Production

The step that decides whether a new model replaces the old is the one where automation does the most harm.

A retrain never gives the same model, so the comparison with production is a comparison of two noisy numbers. We simulated it: 120 candidate retrains, made by resampling the training data and varying settings, against a production model trained the same way. Eighty percent of the candidates were truly a little worse than production, by 3.8 cents of average error on average, and 20% were truly better, judged on 12,000 later listings.

Each was also scored on a validation set of limited size:

| Validation Listings | Rule | Share of Candidates Promoted | Promoted Ones That Were Truly Worse | Average True Change in Error |
| --- | --- | --- | --- | --- |
| Any | Always promote the newest | 100% | 80% | +3.8 cents |
| 300 | Promote if validation error is lower | 35% | 66% | +1.9 cents |
| 1,000 | Promote if validation error is lower | 30% | 53% | +0.6 cents |
| 4,000 | Promote if validation error is lower | 25% | 34% | −0.8 cents |
| 300 | Promote only if clearly lower, at 95% confidence | 1% | 41% | −0.5 cents |
| 1,000 | Same | 2% | 16% | −2.4 cents |
| 4,000 | Same | 5% | 6% | −2.9 cents |

Always promoting the newest model made the product worse, in the typical case. Promoting when validation looked better was barely an improvement on a small validation set, because choosing the better-looking of noisy scores picks luck as often as skill, the winner's curse of [Hyperparameter Search and AutoML](/data-ai/hyperparameter-search). Requiring a clear win promoted rarely and almost always correctly once the validation set was large.

This tells us how to set the rule. A bigger validation set makes the gate sharper. A margin or a confidence rule filters noise at the cost of fewer releases. And when the differences between retrains are tiny, as here, the right decision is often to keep the current model. Add the slice checks from [Evaluating Beyond Averages](/data-ai/slice-evaluation) so that a gain in the average doesn't hide a loss somewhere important.

## Gate 3: Live Checks

A canary release sends a small share of traffic to the new version, as in [Canary Releases and Other Deployment Strategies](/system-design/deployments). The pipeline watches error rate, latency, the share of missing inputs and the distribution of predicted prices, and rolls back if one crosses a limit.

The metrics that decide must be ones the pipeline can compute within the canary period, which for outcomes like "sold within two weeks" is longer than the canary, so use proxies, such as how often a seller edits the suggestion.

## Testing the Pipeline Itself

Breck and colleagues at Google published the ML Test Score, a rubric of 28 tests and monitoring needs for production readiness and for reducing ML technical debt. Their point applies to pipelines: the model's behavior is hard to specify in advance, so teams test the surrounding machinery and the data. Useful tests for the pipeline:

- Training on a tiny dataset runs end to end in minutes
- A model with deliberately bad inputs is rejected by the gates
- A rollback works, as rehearsed in [Model Registries and Versioning](/data-ai/model-registry)
- The same inputs, seed and code give the same model

## Dangers of Full Automation

- **Feedback loops**: retraining on data shaped by the model's own suggestions, as in [Technical Debt in ML Systems](/data-ai/ml-technical-debt)
- **Runaway cost**: a trigger that fires every hour on a large model
- **Silent staleness**: a pipeline that has been failing for weeks while the old model keeps serving, so alert on the pipeline too
- **No human in the loop** for decisions with real consequences

## Key Points

- A pipeline replaces memory and hand-offs with repeatable steps that each produce recorded output
- Gates, on the data, against production and on live traffic, decide whether a run continues
- <u>In our simulation always promoting the newest model made things worse, and only a clear win on a large validation set promoted reliably better ones</u>
- Climb the automation levels one at a time, and stop where more automation costs more than it saves
- Alert on the pipeline itself, since it fails silently while the old model keeps serving
