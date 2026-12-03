> **Training-serving skew** is a difference between the features a model learned from and the features it receives in production, and it quietly lowers accuracy without any error message. A **feature store** reduces it by defining each feature once, computing it for both uses, keeping history for training and fresh values for serving, and making the definitions easy to find and reuse.

A model is only as good as the numbers it is given, and those numbers are produced twice. In training, a data scientist computes them in a notebook from a warehouse table. In production, an engineer recomputes them inside a service, from a different source, in a different language, under a deadline. [Serving Data to Analysts, Models and Applications](/data-ai/serving-data) described one risk of this, using the future by mistake. This page covers the rest.

## Where Skew Comes From

Take one feature for the price model: the average sold-to-list ratio of the book's subject over the market, a number that moves day by day. In training it is looked up for each listing's date. In production it is looked up for today.

We simulated a market index that drifts daily and a linear model trained on the correct value. Then we fed the model the same feature, built in other ways. The error is in percentage points of price.

| How the Feature Reached the Model | Average Error |
| --- | --- |
| Predicting the average, no feature | 18.2 |
| Same definition, fresh values | 4.8 |
| Refreshed every day | 4.8 |
| Refreshed every 3 days | 5.5 |
| Refreshed every 7 days | 6.6 |
| Refreshed every 14 days | 7.7 |
| Refreshed every 30 days | 10.8 |
| Online code uses a 30 day average instead of the daily value | 8.7 |
| 15% of lookups miss and fall back to 0 | 6.4 |
| Percent in the online code, fraction in training | 1,371 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Average error by how the feature was delivered">
<div class="hbar peak"><span>Same as training</span><span class="track"><span class="fill" style="--w: 44%"></span></span><span class="value">4.8</span></div>
<div class="hbar"><span>Refresh weekly</span><span class="track"><span class="fill" style="--w: 61%"></span></span><span class="value">6.6</span></div>
<div class="hbar"><span>Lookups miss 15%</span><span class="track"><span class="fill" style="--w: 59%"></span></span><span class="value">6.4</span></div>
<div class="hbar"><span>Different definition</span><span class="track"><span class="fill" style="--w: 81%"></span></span><span class="value">8.7</span></div>
<div class="hbar"><span>Refresh monthly</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">10.8</span></div>
</div>
<figcaption>Each is a plausible production shortcut, and none raises an error message</figcaption>
</figure>

The units case is extreme by design and shows the worst version: a model still returns numbers. The milder rows are more dangerous, because a team looks at a service that is up, a model that returns a price and a dashboard with nothing red. The score just got worse. 

A feature that moves quickly, like this index, is the most sensitive to staleness. A feature that barely moves, like a book's edition number, can be refreshed monthly with no harm.

## The Three Kinds of Skew

| Kind | Cause | Example |
| --- | --- | --- |
| Logic | Two code paths compute the "same" feature | A 30 day average in one and the last value in the other |
| Data | The inputs differ in time or availability | A lookup that is a week stale, a cache that misses |
| Definition | Units, encodings or missing value rules differ | Percent versus fraction, "unknown" coded as 0 or as missing |

Zinkevich's "Rules of Machine Learning" has a rule titled "Measure Training/Serving Skew", and elsewhere advises saving the features used at serving time. The reasoning is simple: the only features you can be sure the model will see are the ones you logged when it was serving.

## What a Feature Store Does

<figure class="diagram">
<div class="flow">
<div class="node">Raw events and tables</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Feature definitions, written once</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Offline store, with history</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Training sets</div>
</div>
<div class="flow">
<div class="node hl">Feature definitions, written once</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Online store, latest values</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Model in the app</div>
</div>
<figcaption>One definition feeds a store of history for training and a store of latest values for serving</figcaption>
</figure>

A feature store has four jobs:

- **One definition per feature**, in code and with an owner, so training and serving run the same logic
- **An offline store with history**, so a training set can be built by a point-in-time join, the value as of each example's date, as in [Slowly Changing Dimensions](/data-ai/slowly-changing-dimensions)
- **An online store of latest values**, fast enough for the app, usually a key-value store as in [Key-Value Stores](/system-design/key-value-stores)
- **A registry**, a searchable catalog with descriptions, owners and freshness, similar to what [Metadata, Catalogs and Lineage](/data-ai/metadata-lineage) describes for data

A process called materialization copies freshly computed values from the offline side to the online store on a schedule or from a stream. Its schedule is the refresh rate in the table above, so it should be chosen from how fast the feature moves, not from what is convenient.

## Is a Store Always Needed?

No. A team with one model, one data source and features that are simple functions of the request needs no feature store.

A shared function that both the training job and the service import, with a test that they agree, removes most skew at much lower cost. A store pays off when many models share features, when features need history or streaming computation, or when several teams otherwise write the same feature again, each with its own bug.

## Catching Skew That Slips Through

- **Log the features** the service actually used for each prediction
- **Recompute** them offline for a sample and compare with the logged values
- **Alert** on features whose distribution or missing rate changes, as in [Testing and Monitoring Data Quality](/data-ai/data-quality-checks)
- **Compare** the score on recent logged traffic with the score on the offline test set. A gap points to skew or to the shifts in [Data Distribution Shifts](/data-ai/distribution-shift)

## Key Points

- Training-serving skew lowers accuracy silently, since nothing crashes
- The three kinds are logic, data and definition, and all appeared in our simulation as rises in error
- <u>Fast-moving features are the most sensitive to staleness, so choose the refresh rate from how fast a feature moves</u>
- A feature store defines features once, keeps history for training and fresh values for serving
- Small teams can often use a shared function with a test, and log serving features to check for skew
