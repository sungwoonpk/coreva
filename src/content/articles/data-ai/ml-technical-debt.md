> **Technical debt** is the future cost of a shortcut taken now, and machine learning adds kinds of it that ordinary code does not have: models entangle their inputs, depend on data that others control, feed on their own predictions, and are used by people nobody listed. Sculley and colleagues at Google argued that quick wins in ML are never free, and the debt shows up as maintenance cost long after the model ships.

The price suggestion has been through a lot in this phase: a baseline, labels, a time split, a new feature, a registry and a pipeline. It is now a system with parts that depend on each other, and some of those dependencies are invisible. This page covers the kinds of debt that appear in such systems, with two small experiments that show how quietly they grow.

## What the Paper Says

In "Hidden Technical Debt in Machine Learning Systems" (NIPS 2015), Sculley and colleagues use the software engineering idea of technical debt and argue that real-world ML systems commonly incur large ongoing maintenance costs. They explore risk factors that are specific to ML, which their abstract lists as boundary erosion, entanglement, hidden feedback loops, undeclared consumers, data dependencies, configuration issues, changes in the external world and a variety of system-level anti-patterns.

The paper's point is that the model is a small part of the system, and most of the debt lies in the rest.

## Entanglement

Models mix their inputs. Change one input, remove one, or fix one, and the model's use of the others changes too, a property often summed up as changing anything changes everything. We saw the effect in a small case. Book age and the new edition flag are correlated, at 0.38, because older books are more likely to have a newer edition. We trained a ridge regression with and without the flag:

| Model | Weight on Age | Average Suggestion Change From Dropping the Flag | Listings Whose Suggestion Moved by Over $2 |
| --- | --- | --- | --- |
| With the flag | −0.110 | | |
| Without the flag | −0.183 | $6.22 | 79% |

Removing one input changed the weight on a different input by two thirds, since age now had to carry some of the flag's effect, and the suggestion moved by more than $2 for four listings in five. Nobody touched the age column, and its meaning inside the model changed. This is why a fix to one feature or one upstream table requires re-evaluating the whole model, not just the part that was edited.

It also means that features can't be reasoned about one at a time. A feature that looks harmless to drop may be quietly holding up two others.

## Hidden Feedback Loops

The most surprising debt comes when a model's output changes the data it later learns from. The price suggestion is exactly that. Sellers who accept a suggestion post it, and the price at which that book sells becomes tomorrow's training label, so the model begins to learn its own earlier guesses.

We simulated it. For six months every price was set by sellers alone. From month 6, a share of sellers accepted the suggestion as their price. The model was retrained each month on the last three months of sold prices. In month 12, the true market jumped 25% for every book, and we followed the model for 18 months after. The results are averages of four runs.

| Share of Sellers Following the Suggestion | Average Error vs the True Value, Months 12 to 29 | Average Error vs the Recorded Sold Price | Suggestion vs True Value, Month 15 | Month 29 |
| --- | --- | --- | --- | --- |
| 0% | $2.00 | $4.34 | 1% too high | 2% too low |
| 50% | $3.66 | $2.51 | 11% too low | 4% too low |
| 80% | $6.57 | $1.39 | 17% too low | 11% too low |
| 95% | $10.01 | $0.51 | 22% too low | 22% too low |

<figure class="chart">
<div class="hbars" role="img" aria-label="Average error against the true value and against recorded prices as more sellers follow the suggestion">
<div class="hbar"><span>True error, 0% follow</span><span class="track"><span class="fill" style="--w: 20%"></span></span><span class="value">$2.00</span></div>
<div class="hbar"><span>True error, 50% follow</span><span class="track"><span class="fill" style="--w: 37%"></span></span><span class="value">$3.66</span></div>
<div class="hbar"><span>True error, 80% follow</span><span class="track"><span class="fill" style="--w: 66%"></span></span><span class="value">$6.57</span></div>
<div class="hbar peak"><span>True error, 95% follow</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">$10.01</span></div>
<div class="hbar"><span>Error vs recorded price, 95% follow</span><span class="track"><span class="fill" style="--w: 5%"></span></span><span class="value">$0.51</span></div>
</div>
<figcaption>The more the suggestion shapes the data, the better it looks on the recorded prices and the worse it is</figcaption>
</figure>

With no one following the suggestion, the model noticed the jump and caught up within three months.

When nearly everyone followed it, the recorded prices were the suggestion, so the model learned that its own old output was right. It stayed 22% below the true value for the full 18 months, and the error measured against recorded sales fell to 51 cents. A dashboard built on those recorded prices would show a model that was getting better.

The loop is hard to see because it is not a bug. Nothing fails, and the offline metric improves. Ways to loosen it:

- Log the suggestion shown next to the final price, and don't treat anchored sales as independent evidence
- Keep a small share of sellers who see no suggestion, or a randomized one, and train and evaluate on them, as in [Controlled Experiments and A/B Tests](/data-ai/ab-testing) and [Adaptive Experiments and Bandits](/data-ai/bandits)
- Use outside signals the suggestion can't affect, such as buyers' search behavior
- Be wary of any label produced by users reacting to the model

## Undeclared Consumers and Data Dependencies

A model's output is easy to reuse. A dashboard reads the suggestion, a finance script treats it as the expected price, a partner team feeds it into their own model. None of them is listed anywhere, so any change to the model, such as rescaling or a new version, breaks them with no warning.

The mirror image is the dependency a model has on its inputs. If an upstream team changes how they compute a column, or a table stops being updated, our model changes without our having touched anything.

Both directions need to be declared, with owners, which is what [Data Contracts and Schema Changes](/data-ai/data-contracts) and [Metadata, Catalogs and Lineage](/data-ai/metadata-lineage) are for.

## Other Kinds

| Debt | What It Looks Like |
| --- | --- |
| Boundary erosion | No clear line between model, features and application, so a change anywhere spreads |
| Configuration | Settings spread across scripts and flags, and nobody knows which combination is live |
| Changes in the external world | Thresholds that were right last year, as in [Data Distribution Shifts](/data-ai/distribution-shift) |
| Dead experimental paths | Old code and features kept just in case, so each change must consider them |
| Missing tests | No check that a retrained model is sane, as [Automating Training and Release](/data-ai/mlops-automation) argues |

Breck and colleagues at Google followed the paper with the ML Test Score, a rubric of 28 tests and monitoring needs for production readiness and for reducing ML technical debt. It is a ready checklist for deciding which of these to pay down first.

## Paying It Down

- Draw the system on one page, with every input, every consumer and every owner
- Remove features that don't earn their place, since each one is a dependency, as in [Selecting Features](/data-ai/feature-selection)
- Keep a held-out slice that the model never influences, to measure its true quality
- Test the data and the pipeline, not only the model
- Make changes small and reversible, with versions, as in [Model Registries and Versioning](/data-ai/model-registry)
- Retire what is no longer used

## Key Points

- ML systems carry extra debt: entanglement, feedback loops, undeclared consumers and data dependencies
- Changing one input can change how the model uses the others, even those that were not touched
- <u>A model trained on data its own output shaped can look better on recorded results while getting worse</u>
- Keep a slice of traffic the model doesn't influence, so quality can be measured honestly
- Declare consumers and dependencies, and test the system around the model
