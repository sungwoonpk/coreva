> A **counterfactual explanation** answers "what would have to change for the outcome to be different?" It names a nearby input that the model treats differently, such as "if the asking price were $34.60, this listing would likely sell within two weeks". It gives a person something to act on, which feature scores do not, but it is only useful if the change is possible and if the model's link to the outcome is real.

[Local Explanations with LIME and SHAP](/data-ai/local-explanations) says how a model computed a prediction. A seller who is told their listing is unlikely to sell usually asks something else: what should I do? Wachter, Mittelstadt and Russell proposed counterfactuals for exactly this. In their words, such explanations describe the smallest change to the world that can be made to obtain a desirable outcome, and they can be given without opening the black box.

## An Example

We trained a classifier to predict whether a listing will sell within two weeks, using the asking price, the number of photos, whether it offers free shipping, and the usual book details. Its accuracy was 76.8% on held-out listings.

One listing had an asking price of $36.90, no photos and free shipping, and a 34% chance of selling quickly. Searching for the nearest listing the model would call likely to sell (50% or more) gave three answers, depending on what we allowed to change.

| What May Change | Counterfactual |
| --- | --- |
| Only the asking price | Ask $34.60, a cut of 6% |
| Only photos and shipping | Add 3 photos |
| Price and photos | Ask $34.60, with no photos added |

Each reads as advice: "Lower the price by about $2, or add three photos." The statement doesn't mention the model's weights, the other listings or any technique. It needs only the ability to ask the model a question with changed inputs.

## How It Is Found

A counterfactual is the solution to a small search: find the input closest to this one, in the ways that can change, for which the model's answer flips. For a handful of inputs, a grid search suffices, and larger problems use optimization. Three choices define the result.

- **Which inputs may change.** Age and edition are facts. Price, photos and shipping are choices. Only the second kind should appear in an explanation
- **How distance is measured.** Changing one input a lot or three inputs a little can be the same distance. Preferring fewer changes gives shorter advice, and preferring small changes to each gives more realistic advice
- **Which direction counts as better.** Wachter and colleagues set out three aims for explanations, including to provide grounds to contest the decision if the outcome is undesired. The counterfactual should lead toward the outcome the person wants

## What the Choices Do

We repeated the search for 60 listings the model rated below 40% likely to sell, under three rules for what could change.

| What May Change | Listings Where a Counterfactual Was Found | Typical Change |
| --- | --- | --- |
| Only the asking price, up to a 50% cut | 59 of 60 | Median cut of 18% |
| Only photos and shipping | 23 of 60 | Mostly photos |
| Price, photos and shipping | 60 of 60 | Median price cut of 18%, and 7% needed photos |

Photos and shipping alone could help fewer than half of the listings.

A tool that only suggested those would leave most sellers with no advice. Price is the strong lever in this simulation, because we built it that way, and it is also the lever that costs the seller money. A good explanation can show several options and let the person choose. The set of listings with no counterfactual at all matters too, since "nothing you can change will help" is also information.

## Problems

**Actionability.** A counterfactual such as "if the book were two years newer" is true of the model and useless to the seller. Mark each input as changeable, fixed, or changeable only in one direction. Age can't decrease, and a seller can't un-publish a newer edition.

**Many answers.** There are usually many counterfactuals of similar size. Different search settings give different ones, and none is "the" explanation. Offering a few diverse options is more honest than one.

**Association, not cause.** The model learned that listings priced lower sold faster.

Cutting the price of this listing causes a faster sale only if the link is causal. If cheap listings sell faster because cheap books are in demand, cutting the price of an unpopular book may not help. Counterfactuals are statements about the model. Treating them as predictions about the world needs causal reasoning, as in [Causal Inference from Observational Data](/data-ai/causal-inference), or a live experiment as in [Controlled Experiments and A/B Tests](/data-ai/ab-testing).

**Shifting ground.** A counterfactual valid today may fail after the model is retrained or the market moves, so a recommended action should carry a date or a version.

**Gaming and fairness.** If an explanation tells people which inputs flip a decision, some will change those inputs without changing the underlying fact. For some decisions that is desirable and for others, such as fraud checks, it isn't. If the cost of reaching the counterfactual differs by group, as when one group needs a larger change, the explanation reveals an unfairness that deserves its own look, as in [Group Fairness Metrics](/data-ai/fairness-metrics).

## When to Use Them

| Situation | Counterfactual Helps? |
| --- | --- |
| A person was denied or flagged and can act | Yes, if the inputs are changeable and the link is real |
| An auditor needs the model's overall logic | No, use global methods |
| A developer debugs one prediction | Sometimes, as a probe: try a small change and see |
| The decision is fully automatic and has no appeal | The explanation is a courtesy, so consider adding an appeal |

## Key Points

- A counterfactual names the smallest change that would flip the outcome, so it gives a person something to do
- In our example, a 6% price cut or three added photos moved a listing from 34% to at least 50% likely to sell
- <u>Only inputs a person can change should appear, and price alone helped 59 of 60 listings where photos and shipping alone helped 23</u>
- Many counterfactuals exist at similar cost, so show a few
- They describe the model, so treat them as predictions about the world only with causal evidence
