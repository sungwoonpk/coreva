> A **baseline** is the simplest approach that already works, and every model has to beat it to earn its place. A baseline can be a constant, a hand written rule or a plain linear model. It gives a score a number to mean something against, and it often shows that most of a gain came from a better input and not from a fancier model.

A score of $3.22 average error says nothing alone. It could be excellent or embarrassing, and only a comparison tells. [Framing a Problem for Machine Learning](/data-ai/framing-problems) said to set the bar before training, and [Requirements for ML Systems](/data-ai/ml-requirements) showed that a simple model can meet the requirements. This page builds the bar as a ladder, one rung at a time.

## The Ladder

We trained on 4,800 simulated listings from the first 24 months and scored each rung on 1,200 listings from the next six months, always on the same test.

| Rung | What It Does | Average Error |
| --- | --- | --- |
| 1 | Suggest half the list price | $17.94 |
| 2 | List price times the typical sold share | $12.25 |
| 3 | The same, using the typical share for each condition | $11.88 |
| 4 | A table of shares for each age band and condition | $8.21 |
| 5 | Ridge regression on list price, age, condition and subject | $7.61 |
| 6 | Gradient boosted trees on the same inputs | $7.53 |
| 7 | A table by age band, condition and new edition flag | $4.89 |
| 8 | Ridge regression with the new edition flag | $3.22 |
| 9 | Gradient boosted trees with the new edition flag | $3.26 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Average error for each rung of the baseline ladder">
<div class="hbar"><span>1 Half the list price</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">$17.94</span></div>
<div class="hbar"><span>2 Typical share</span><span class="track"><span class="fill" style="--w: 68%"></span></span><span class="value">$12.25</span></div>
<div class="hbar"><span>4 Age by condition table</span><span class="track"><span class="fill" style="--w: 46%"></span></span><span class="value">$8.21</span></div>
<div class="hbar"><span>6 Trees, no flag</span><span class="track"><span class="fill" style="--w: 42%"></span></span><span class="value">$7.53</span></div>
<div class="hbar"><span>7 Table with flag</span><span class="track"><span class="fill" style="--w: 27%"></span></span><span class="value">$4.89</span></div>
<div class="hbar peak"><span>8 Ridge with flag</span><span class="track"><span class="fill" style="--w: 18%"></span></span><span class="value">$3.22</span></div>
</div>
<figcaption>Average error on the later months. The largest drops come from better inputs and rules, not a bigger model</figcaption>
</figure>

Read the table by the size of each step, not by the final row. Going from rung 4 to rung 6, a table to boosted trees, gained about 70 cents.

Adding the new edition flag, a column that says whether a newer edition of the book exists, cut the error of the same models by more than half. A hand written table with that flag, at rung 7, beat the boosted trees without it. 

The simulation built that effect in, and real data won't be as clean, but the pattern is common: the gain is usually in what the model knows, not in which model it is.

## Why Start Simple

Zinkevich's "Rules of Machine Learning", from Google, starts with "Don't be afraid to launch a product without machine learning" and says that if machine learning is not required, don't use it until you have data. Three practical reasons support this.

- **A baseline tells you if learning helps at all.** If the best model is close to the best rule, the added cost of training, serving and monitoring has to be justified some other way
- **It finds problems early.** A broken join or a leaking column shows up when a trivial rule scores suspiciously well
- **It can be the fallback.** When the model service fails, the rule is what keeps the product working

Rule 3 of the same guide says to choose machine learning over a complex heuristic, because a complex heuristic is unmaintainable. The rungs above show where the line sits: a few readable rules are a fine baseline, and a pile of special cases is the thing learning should replace.

## Kinds of Baseline

| Baseline | Example in the App | Use When |
| --- | --- | --- |
| Constant | The global median share | Always, as the floor |
| Simple rule | Share by age band and condition | Domain experts can already state the logic |
| What is done today | A seller's own guess, or last semester's price list | A process already exists |
| Naive forecast | Last month's average for the same subject | Data has time order |
| Simple model | Ridge regression | Needed to tell how much the model type matters |
| Human | A staff member pricing 200 books | The task is something people do |

## Turning a Heuristic Into a Feature

A good rule need not be discarded when a model arrives. The guide says to turn heuristics into features or handle them outside the model. 

We tested it: feeding the rung 7 table's suggestion into the ridge model as one more input gave $3.23, the same as without it ($3.22), because the model had already learned what the table knew. When a rule encodes knowledge the data can't show, such as a new policy, the same move would carry it into the model.

## Comparing Fairly

A baseline is only useful if the comparison is fair. 

Use the same split, the same measure and the same data for every rung, and give the baseline the same tuning effort as the model. A model tuned for a week against a baseline that was never tuned proves little, as [Comparing Models Fairly](/data-ai/comparing-models) explains. Differences of a few cents should be checked against the noise of the test set before anyone celebrates, which is the subject of [Experiment Tracking and Reproducibility](/data-ai/experiment-tracking).

## Key Points

- A baseline is the simplest thing that works, and a score means something only against it
- Build a ladder of constants, rules and simple models, and look at the size of each step
- <u>In our simulation a better input was worth far more than a bigger model</u>
- A baseline also finds data problems early and serves as the fallback when the model is down
- Give the baseline the same split, measure and tuning effort as the model
