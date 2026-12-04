> **Interpretability** is the ability to understand why a model made a prediction, in terms a person can check. It matters because a model can score well for the wrong reason, because people affected by a decision may need grounds to contest it, and because rules and safety reviews often ask for reasons. The two broad routes are models that are understandable by design and methods that explain a model after training.

Every model so far in this book has been judged by a score. A score tells you how often the model is right on a test set, and nothing about why. This page opens the part of the book on responsible AI with a case where the score misleads, then lays out what kinds of explanation exist and what each can do.

## A Right Answer for the Wrong Reason

Suppose the app adds a classifier that predicts whether a listing will sell within two weeks. During data collection, someone adds a field: whether the listing used the "quick post" template, which stamps a badge on the photo.

In our history, listings that sold carried the badge 90% of the time, because the quick-post button was only shown to sellers who had already sold something. The badge doesn't cause anything. It marks a kind of seller.

We trained the same boosted tree classifier twice on simulated listings, once without the badge and once with it, and scored them two ways. In a validation set built the same way as the training data, the badge still lined up with outcomes 90% of the time.

In a test set that imitates the future, where every seller can use the template and the badge carries no information, it was random.

| Model | Accuracy on a Validation Set With the 90% Badge Link | Accuracy When the Badge Carries No Information |
| --- | --- | --- |
| Without the badge | 76.8% | 76.8% |
| With the badge | 90.7% | 60.1% |

The model with the badge looked 14 points better in validation, and it was 17 points worse in use. Nothing in the score warned us.

A different check did: **permutation importance**, which shuffles one input at a time and measures how much accuracy falls. Shuffling the badge cost 0.30 in accuracy, more than shuffling the asking price at 0.26, even though the asking price is what actually drives a sale. A person looking at that list would ask why a sticker matters more than the price.

This failure has a name, a **shortcut**, and it is the same family as the leakage of [Data Leakage](/data-ai/data-leakage). The score can't separate a model that learned the task from one that learned an accident of the data. Looking inside can.

## Why Look Inside

| Reason | Example in the App |
| --- | --- |
| Debugging | Finding the badge shortcut before release |
| Trust and adoption | A seller is more likely to accept a price that comes with reasons |
| Contesting a decision | A seller flagged as suspicious needs to know what to dispute |
| Safety and legal review | A reviewer or regulator asks what the model relies on, as in [AI Regulation and the EU AI Act](/data-ai/ai-regulation) |
| Science and insight | A pricing model that shows how age and edition move prices teaches the team something |

Wachter, Mittelstadt and Russell argued in a legal paper that explanations should give grounds to contest an automated decision, and that they can be given without opening the black box. Not every use needs the same kind of explanation. A developer wants to see the whole model, and a seller wants one sentence about one listing.

## Kinds of Explanation

- **Intrinsic or interpretable by design.** The model is simple enough to read: a short rule list, a linear model, a small tree. See [Inherently Interpretable Models](/data-ai/interpretable-models)
- **Post hoc.** A method applied to a trained model of any kind, which estimates what it relied on
- **Global.** Which inputs matter across the whole dataset, as in [Feature Importance and Partial Dependence](/data-ai/global-explanations)
- **Local.** Why this one prediction came out as it did, as in [Local Explanations with LIME and SHAP](/data-ai/local-explanations)
- **Counterfactual.** What would have to change for a different outcome, as in [Counterfactual Explanations](/data-ai/counterfactuals)

## The Debate

Rudin argues in a 2019 paper that, for high-stakes decisions, explaining a black box is the wrong approach.

She says it is likely to perpetuate bad practices and can potentially cause catastrophic harm, and that the way forward is to design models that are inherently interpretable. 

Others hold that explanations of complex models are useful for debugging and for oversight where accuracy gains matter. The pages ahead show evidence for both sides: simple models can match complex ones on tabular data, and explanations of complex models have real limits, as [The Limits of Explanations](/data-ai/explanation-limits) shows.

## A Practical Stance

- Ask early who needs an explanation and for what decision, since that fixes the type
- For decisions that affect people's money, access or safety, try an interpretable model first
- Use post hoc tools to debug, and don't treat their output as proof of how the model works
- Keep a check that would have caught the badge: look at importance and examples before trusting a score

## Key Points

- A model can score well for a reason that won't hold in use, and the score alone can't tell
- In our test a badge shortcut raised validation accuracy from 76.8% to 90.7% and dropped real accuracy to 60.1%
- <u>Permutation importance put the badge above the asking price, which is the cue to investigate</u>
- Explanations differ in kind: built in or after the fact, whole model or one prediction, or what would change the outcome
- Choose the kind from who needs the explanation and what decision it supports
