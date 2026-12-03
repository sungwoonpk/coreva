> A **model registry** is a catalog of trained models with their versions, where each version records which code, data and settings produced it, how it scored, and what stage it is in: candidate, staging, production or retired. It lets a team answer which model is serving right now, why it was chosen, and how to go back to the last good one.

Without a registry, models live in folders named `final`, `final2` and `final_really`. The price suggestion in the app needs better than that.

When a seller complains about a strange price, someone has to find out which model made it, and when a new model misbehaves, someone has to put the old one back before lunch. [Experiment Tracking and Reproducibility](/data-ai/experiment-tracking) keeps a record of each training run. The registry is where a run's output becomes a named, versioned thing the app can use.

## What a Version Records

A registered version ties together everything needed to trust and reproduce a model:

| Field | Example for a Price Model |
| --- | --- |
| Name and version | price-suggester, version 7 |
| Artifact | The saved model file and its hash |
| Run | A link to the training run, with code commit, settings and seed |
| Data | Fingerprint and date range of the training data |
| Metrics | Average error overall and per slice, on a named test set |
| Input and output schema | Which columns, types and units it expects, as in [Data Contracts and Schema Changes](/data-ai/data-contracts) |
| Stage | Candidate, staging, production or archived |
| Owner and notes | Who approved it, and why |

The hash matters. We trained the same small neural network twice with the same seed and the same data and hashed its predictions, getting 1171b5fb both times. With another seed the hash was 133f375f. A registry that stores the hash can tell you whether a retrain truly reproduced a model, and whether the file in production is the file that was approved.

## Package the Whole Pipeline

A model alone is not enough, since it expects inputs prepared in a particular way. If the registry stores only the weights, the service has to rebuild the preparation separately, which is how the skew of [Feature Stores and Training-Serving Skew](/data-ai/feature-stores) begins. Store the preprocessing together with the model, or store a reference to a versioned feature definition. A version should be something you can load and call without extra knowledge.

## Stages and Promotion

A version moves through stages, and each move should have a rule.

<figure class="diagram">
<div class="flow">
<div class="node">Candidate, just trained</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Staging, checked on held-out data</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Production, serving traffic</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Archived, kept for rollback</div>
</div>
<figcaption>Each arrow is a promotion with a rule, and an archived version can come back</figcaption>
</figure>

We tried a promotion rule on five candidates for replacing the production price model, which had an average error of $3.26. The rule had two parts: the overall error must be lower, and no subject's error may be more than 5% higher than production's.

| Candidate | Overall Error | Worst Subject Compared With Production | Decision |
| --- | --- | --- | --- |
| Trained on the last 12 months | $2.87 | 4% better | Promote |
| Trained on the last 6 months | $2.56 | 4% worse | Promote |
| Trained on the last 2 months | $2.82 | 11% worse | Block, a person looks |
| Same model, only 25 trees | $3.87 | 46% worse | Block |
| Ridge without the subject column | $4.39 | 125% worse | Block |

The third candidate shows why overall error alone is not a gate. It beat production by 44 cents on average and still did worse on one subject.

A slice with a few hundred listings is noisy, as [Evaluating Beyond Averages](/data-ai/slice-evaluation) showed, so the rule does not reject automatically. It asks a person to decide with the numbers in front of them. Teams tune such rules to their risk: a pricing hint can tolerate a lot, and a model that approves loans cannot.

## Serving and Rollback

A registry is useful only if the serving system reads from it. The app asks for "price-suggester in production" and gets whatever version holds that stage, so switching the stage switches the model with no code change.

- **Roll out gradually.** Send a small share of traffic to the new version first, as in [Canary Releases and Other Deployment Strategies](/system-design/deployments), and compare it with the old one on live outcomes
- **Keep the last good version loaded or ready.** Rollback should be changing a pointer, not retraining
- **Practice it.** A rollback that has never been run is a guess
- **Make a version immutable.** Never overwrite a registered artifact, since the record would then describe a different model

A model is also a dependency of other things: the app that calls it, a dashboard that reads its output, a downstream team. Record who consumes each model, because [Technical Debt in ML Systems](/data-ai/ml-technical-debt) shows how unknown consumers turn a harmless change into an incident.

## Governance

For some domains, the registry doubles as an audit log. It can answer who approved a version, on what evidence, and what data it saw, which matters when a regulator or a customer asks, as in [Model Cards and Datasheets](/data-ai/documentation). A short description in each version, written when it is registered, costs minutes and saves hours later.

## Key Points

- A registry names and versions models, and links each to its run, data, metrics and stage
- Store a hash of the artifact, so you can tell a reproduced model from a different one
- Package preprocessing with the model so serving doesn't rebuild it differently
- <u>Promotion rules should check slices as well as the overall score, and send close calls to a person</u>
- Rollback should be a pointer change to a version that is kept ready, and practiced
