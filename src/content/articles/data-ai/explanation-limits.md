> An explanation is a summary of a model made by a second procedure, and the summary can be wrong. Some methods give maps that are independent of the model, some depend on queries that can be detected and gamed, and many credit inputs in ways that change with unrelated choices. Treat an explanation as evidence to be tested, never as a proof of how a model works.

The last three pages gave tools that produce neat output: ranked bars, contribution tables, one-line advice. Neat output invites trust. This page collects the ways that trust has failed, with a small demonstration of the most worrying one.

## Plausible Is Not Faithful

An explanation is **faithful** if it reflects what the model really does, and **plausible** if it looks sensible to a person. They are different. A bar chart that puts "age" and "new edition" at the top looks plausible for any price model, including one that doesn't use them.

Adebayo and colleagues tested this for saliency maps, which highlight the pixels an image classifier supposedly used.

In their words, reliance solely on visual assessment can be misleading. They found that some existing saliency methods are independent both of the model and of the data generating process, so they would give the same pictures for a model with randomized weights. Such methods are inadequate for tasks that are sensitive to the model or the data. They proposed sanity checks, such as randomizing the model's parameters and confirming that the explanation changes.

The same test can be run for any explanation: break the model on purpose, then see whether the explanation notices. An explanation that cannot distinguish a trained model from a broken one tells you about the data or the method, not the model.

## The Answer Depends on the Method

Take the same prediction, explained two ways, and the stories can differ. We showed how the story depends on the **background data** and on **correlated inputs** in [Local Explanations with LIME and SHAP](/data-ai/local-explanations) and [Feature Importance and Partial Dependence](/data-ai/global-explanations). Two more examples are worth adding.

**A swap of one input for its stand-in.**

We trained one price model with the book's age and another with a noisy measure of the same age, two reasonable choices. Their average errors were $3.30 and $3.40, close enough that a team could pick either. Permutation importance named age at $4.82 for the first model and the stand-in at $4.66 for the second. Both are right about their model, and a reader of one report would believe a different input was driving prices.

**Importance is not causation.** A model that relies on an input doesn't imply that changing the input would change the outcome in the world. As [Counterfactual Explanations](/data-ai/counterfactuals) noted, a model's reliance on price reflects what it learned from data, which may include confounding, as in [Confounding and Simpson’s Paradox](/data-ai/confounding).

## Explanations Can Be Manipulated

LIME and SHAP work by querying the model on artificial inputs made by perturbing real ones. Slack, Hilgard, Jia, Singh and Lakkaraju pointed out that this can be exploited.

They wrote that post hoc explanation techniques relying on input perturbations are not reliable, and proposed a scaffolding technique that hides the biases of any given classifier. A scaffolded classifier's explanations look innocuous while its predictions remain biased, and they showed it on real datasets including COMPAS.

The trick is that perturbed inputs look different from real ones.

A model that can tell the two apart can behave one way on real data and another way when the explainer asks.

We built a crude version. A review model flags suspicious listings and is biased: it depends strongly on the seller's campus. Campus is correlated with two other signals, as in real data. We trained a detector to tell real rows from rows with each column shuffled independently, which is what a perturbation-based explainer produces. The scaffold sends rows that look shuffled to an innocuous model and real-looking rows to the biased one.

| Model | Mean Flag Score, Campus A | Mean Flag Score, Campus B | Importance of Campus in the Explanation |
| --- | --- | --- | --- |
| Biased model | 0.109 | 0.566 | 0.225, ranked first |
| Same model behind the scaffold | 0.139 | 0.474 | 0.100, ranked second |

The scaffolded model still flagged campus B listings at more than three times the rate of campus A. The explanation, however, cut campus's importance by more than half and moved it down a rank, while two correlated inputs gained importance that they didn't deserve. Our detector was weak, with an AUC of 0.72, and wrongly sent 27% of real rows to the innocuous model, which blunted the attack.

The published scaffold is stronger, and explanations of a model that someone has reason to hide should not be taken at face value.

Checks that don't depend on perturbation help: look at the model's actual outputs by group, as in [Group Fairness Metrics](/data-ai/fairness-metrics), and test with real held-out data, not synthetic variations.

## What the Math Can't Do

Kumar and colleagues showed that Shapley values face mathematical problems when used as feature importance, that fixes bring in further complexity such as causal reasoning, and that the values don't provide explanations suited to human goals. Even a perfect attribution answers "how was this number computed" and not "why did the world give this outcome".

## Using Explanations Responsibly

| Practice | Why |
| --- | --- |
| Run a sanity check by randomizing the model or labels | Shows whether the explanation responds to the model |
| Compare two methods or two models | Disagreement says the story is fragile |
| State the background data, the unit and the method | The answer is relative to them |
| Test the story with an intervention, such as retraining without the input | Reliance is not the same as necessity |
| Audit outputs on real data by group | Doesn't depend on queries that can be detected |
| Prefer an interpretable model where stakes are high | Nothing to approximate, as in [Inherently Interpretable Models](/data-ai/interpretable-models) |

## Key Points

- An explanation is a second procedure's summary of a model, and it can be plausible without being faithful
- Some saliency methods give the same maps for a model with randomized weights
- Two equally good models can produce different importance stories, as our age and stand-in models did
- <u>Perturbation-based explainers can be fooled, and our crude scaffold halved the importance of campus while predictions stayed biased</u>
- Test explanations with sanity checks and real outputs, and prefer interpretable models in high-stakes uses
