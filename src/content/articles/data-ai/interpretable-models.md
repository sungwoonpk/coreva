> An **inherently interpretable model** is one whose own structure can be read: a linear model with a handful of weights, a short decision tree, a rule list, or an additive model whose parts each depend on one input. On tabular data such models are often nearly as accurate as complex ones, which is why they are the first thing to try for decisions that affect people.

[Why Interpretability Matters](/data-ai/why-interpretability) listed two routes: explain a complex model afterward, or choose a model that needs no explaining. This page walks the second route on the price model and measures what it costs in accuracy.

## The Candidates

We trained several models on 4,800 simulated listings and scored them on 1,200 listings from the following months. Each can be read in a different way.

| Model | What You Read | Average Error |
| --- | --- | --- |
| Decision tree, depth 2, 4 leaves | Two questions, four prices | $6.03 |
| Decision tree, depth 3, 8 leaves | Three questions, eight prices | $5.33 |
| Decision tree, depth 4, 16 leaves | A tree that fits on a slide | $4.85 |
| Decision tree, depth 6, 64 leaves | A tree no one reads | $3.98 |
| Ridge regression, 11 weights | A formula with a weight per input | $3.22 |
| Additive boosted model, no interactions | A curve per input, added together | $3.43 |
| Boosted trees, 200 trees, full | Not readable | $3.30 |

The readable options span a wide range. A tree small enough to read in a minute was much worse, at $5.33 against $3.30, because a tree must spend its few splits on the biggest effects and can't express a smooth trend in age or a ratio. The linear model, however, matched the complex one, and the additive model came within 13 cents.

The linear model won because this simulated price is nearly linear in the logs of its inputs. A real market is rarely so tidy, but the pattern in the literature is similar for many tabular problems, which is Rudin's point about not assuming that accuracy requires opacity.

## Types of Readable Model

**Linear and logistic models.** Each input gets a weight whose sign and size can be read. In the app's price model, the weight on "a newer edition exists" was −0.80 on the log of the sold-to-list ratio, so such a book sells for about 45% of the usual share. 

Weights are only comparable when inputs are on the same scale, and correlated inputs share credit in ways that make single weights hard to trust, as [Interpreting Linear Regression](/data-ai/interpreting-regression) discusses.

**Decision trees and rule lists.** A path from root to leaf is a rule, like "age over 4 and a newer edition exists, so suggest a low share of the list price". They show interactions directly and suit people who think in rules. A deep tree stops being readable, and a small tree is unstable: retrain on slightly different data and the top splits can change.

**Additive models.** Each input has its own curve, and the prediction is the sum. We built one by forbidding interactions in a boosted model. Each curve can be plotted, so the effect of age is visible at a glance. The price is that any real interaction, such as age mattering more for some subjects, is invisible unless added by hand. Explainable boosting machines, which fit additive models with optional pairwise terms, belong to this family.

**Scoring systems.** Integer points per feature that add up to a score, as in medical risk calculators. They can be checked by hand and are easy to audit.

## What Interpretable Does Not Mean

- **A big linear model isn't readable.** With 5,000 inputs, no one reads the weights
- **A readable model can still be wrong or unfair.** Reading it just makes the problem visible
- **Readability depends on the reader.** A seller, an auditor and an engineer need different views of the same model
- **A model is only as interpretable as its inputs.** An input like "embedding dimension 37" explains nothing

## Choosing

| Question | Lean Toward |
| --- | --- |
| Does the decision affect someone's money, access or safety? | Interpretable, unless there is clear evidence it fails |
| Is the data tabular with meaningful columns? | Linear, additive or small tree first |
| Are inputs raw pixels, audio or text? | Learned representations, then post hoc tools |
| Is the best interpretable model close to the best complex one? | The interpretable one |
| Is the gap large and the stakes low? | Complex model with monitoring |

The test is cheap: train both and compare on the same held-out data. [Baselines and Heuristics](/data-ai/baselines) already asks for that comparison, and [Choosing Between Trees and Neural Networks for Tabular Data](/data-ai/tabular-model-choice) gives reasons that the simple end often holds up. Report the accuracy gap next to the interpretability gain so that the choice is made with both in view.

## Key Points

- A model is interpretable when a person can read its structure and check its reasoning
- On our price data, a linear model scored $3.22 and an additive model $3.43, against $3.30 for boosted trees
- <u>A tree small enough to read in a minute lost about two dollars of accuracy, so "small" and "accurate" must both be checked</u>
- Linear, tree, additive and scoring models each show a different structure and hide a different thing
- Compare the best interpretable model with the best complex one before accepting opacity
