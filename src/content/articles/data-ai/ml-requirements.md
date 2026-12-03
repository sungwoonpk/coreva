> **Requirements for an ML system** say what the whole product must do, not what the model must score: how fast it answers, how fresh its inputs are, how often it may be wrong and what a wrong answer costs, what data it may use, and what happens when it is down. They are written before modeling, because they decide which models are even allowed.

[Framing a Problem for Machine Learning](/data-ai/framing-problems) ended with a table: the unit, the inputs, the target, the measure and the baseline. That table describes the prediction. It does not yet describe the system around it. A price suggestion that is accurate but takes four seconds to appear is a feature nobody sees. This page adds the requirements a model has to meet to be part of the app.

## What the Product Needs

Google's "Rules of Machine Learning" has a rule that applies here: "First, design and implement metrics" (Rule 2), before building anything. That guide is a good checklist of what to settle early. For the textbook app, the questions look like this:

| Question | Our Answer for the Price Suggestion |
| --- | --- |
| How fast must it answer? | Under 100 ms, because it runs while the seller types |
| How fresh must the inputs be? | Seller inputs are live. Market statistics may be a day old |
| How accurate, on what measure? | Within $5 of the sold price for most listings, average error as low as the rules baseline allows |
| What does a wrong answer cost? | A seller edits a number. Sellers who follow a bad suggestion wait longer to sell |
| What data may it use? | Only what the seller entered and past public sales. No buyer data |
| What if it fails? | Show the form without a suggestion and use the simple rules |
| How often does it change? | Retrained each semester, or sooner if error rises |
| Who owns it? | One named team, who is paged when it breaks |

Every row constrains the design. "No buyer data" rules out features. "Under 100 ms" rules out some model sizes. "Fall back to rules" means the rules must keep working, even though the model is the one being built. Teams that skip this table find the answers later, in production, at a worse price.

## Models and Latency

We trained four models on 4,800 simulated listings and timed predictions on a laptop, one listing at a time, which includes the overhead of the library and not only the arithmetic.

| Model | Average Error on Later Months | Time per Prediction |
| --- | --- | --- |
| Ridge regression | $3.22 | 0.03 ms |
| Gradient boosted trees, 200 trees | $3.31 | 4.4 ms |
| Random forest, 300 trees | $3.43 | 5.8 ms |
| k-nearest neighbors, k = 10 | $3.96 | 0.15 ms |

All four fit inside a 100 ms budget on this machine, so the budget doesn't choose between them.

In this world, where the price falls smoothly with age and condition, the plain linear model is also the most accurate and about a hundred times faster than the trees.

Real data is rarely so tidy, and the best model is a question for later pages, but the lesson holds: a requirement that is easy to meet leaves room to choose the simpler model, and a requirement that is hard to meet, such as 5 ms on a phone, removes the larger ones.

## Accuracy Is a Requirement With a Price

Accuracy requirements should come from what an error costs, not from what feels good. In the same run, 47% of suggestions fell within $2 of the sold price, 78% within $5 and 94% within $10. Which number matters depends on the product.

| If the Suggestion Is... | Then the Requirement Might Be |
| --- | --- |
| Only a starting point the seller edits | Within $5 for most listings, plus no wild outliers |
| Filled in and posted automatically | Far tighter, or a check by a person for any large change |
| Used to warn a seller their price is too high | Few false alarms, since each one annoys someone |

Our run had 6.4% of suggestions off by more than $10 and 0.4% off by more than $20. For a starting point those tails are tolerable, since the seller reads the number. For an automatic posting they would not be, and the requirement would change the whole design, not only the target.

## Requirements the Model Doesn't Own

Several requirements live outside the model and are still part of the system:

- **Freshness**: how stale the inputs may be, which is a data engineering question as in [Serving Data to Analysts, Models and Applications](/data-ai/serving-data)
- **Availability**: what the app does when the model service is slow or down, as in [Model Serving](/system-design/model-serving)
- **Privacy and fairness**: which data is off limits and which groups must be checked, since these shape the data before any model exists
- **Cost**: money for training and serving, which grows with traffic and model size
- **Observability**: what must be logged to tell whether the model is still working, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring)

Paleyes, Urma and Lawrence surveyed published case studies of deploying machine learning and found that practitioners face issues at every stage of the deployment workflow, not only in training. Writing the requirements down is how a team finds out which stages are theirs to worry about.

## Writing Them Down

A short document is enough, and its job is to be checkable. A requirement that can't be measured, such as "the suggestions should feel accurate", has to become one that can, such as "at least 75% within $5 on the latest month of sales". Each requirement then becomes a test the system must pass before release, which is where [Aligning Model Metrics with Goals](/data-ai/metric-alignment) and [Baselines and Heuristics](/data-ai/baselines) pick up the story.

## Key Points

- Requirements describe the whole system: latency, freshness, accuracy, failure behavior, data limits and ownership
- <u>Write each requirement so it can be measured, because it becomes a release test</u>
- Tight limits remove model choices, and loose ones leave room for the simpler model, which in our run was both the most accurate and the fastest
- Accuracy targets should come from what an error costs the user
- Most deployment problems come from the parts around the model, so list those too
