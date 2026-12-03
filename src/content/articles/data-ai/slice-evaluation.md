> **Slice evaluation** reports a model's quality separately for meaningful subsets of the data, such as each subject, each condition or each month, instead of one average over everything. A single number lets a bad pocket hide behind a good majority. But small slices are noisy, so every slice score needs its size and an uncertainty beside it.

[Error Analysis](/data-ai/error-analysis) found problems by reading errors. Slice evaluation turns that into a standing check: a table of scores, one row per group that matters, run every time a model is considered for release. The average was $3.26 for the price model with the new edition flag. For one of the six subjects it was $5.15.

## Why the Average Hides Things

An average weights each group by its size. A subject with 17% of listings can be nearly twice as wrong as the rest and lift the overall number by only about 40 cents. In the model's later months:

| Slice | Share of Listings | Average Error |
| --- | --- | --- |
| All listings | 100% | $3.26 |
| Five subjects | 83% | $2.54 to $3.36 |
| The subject whose market dropped | 17% | $5.15 |

If the release rule is "overall error under $3.50", this model passes. If a seller of the weak subject sees prices about $5 too high on average, they get worse advice than everyone else, and for them the model is the problem. Which slices count depends on who is harmed: for fairness, groups of people, as in [Group Fairness Metrics](/data-ai/fairness-metrics); for reliability, the kinds of input the product sees most.

## Choosing Slices

| Kind of Slice | Examples in the App |
| --- | --- |
| Categories of the input | Subject, condition, age band, price band |
| Rare or risky cases | Books with a newer edition, very high prices, missing fields |
| Time | Each month, the first week of a semester |
| Who is affected | New sellers, sellers from different campuses |
| Known failures | Cases that caused complaints before |

Start from the product, not from the data: ask who would be hurt by a bad suggestion and which situations are rare but costly. Error analysis supplies more slices over time, since every pattern found becomes a row.

## Absolute and Relative Error

A slice table can mislead when the unit differs. In dollars, books listed above $100 had an average error of $5.00 and those below $50 had $1.41, a factor of 3.5. In percent of the sold price the three price bands are the same:

| List Price | Share of Listings | Average Error in Dollars | Average Error in Percent of Sold Price |
| --- | --- | --- | --- |
| Under $50 | 12% | $1.41 | 10.9% |
| $50 to $100 | 52% | $2.58 | 10.6% |
| Over $100 | 35% | $5.00 | 11.3% |

The large dollar error on expensive books reflects the price level and not poor modeling, and a relative measure shows it. Choose the unit that matches how a seller would judge the miss. A $5 error on a $20 book is not the same as on a $200 book.

## Small Slices Are Noisy

The slice table is only useful if its numbers can be trusted, and the average of a handful of listings can't. We resampled the model's errors on 2,400 listings to see how much the average error of a slice moves with its size. The true average over everything was $3.32.

| Listings in the Slice | Range the Average Could Plausibly Fall In |
| --- | --- |
| 10 | $1.51 to $5.88 |
| 25 | $2.08 to $4.78 |
| 100 | $2.68 to $4.06 |
| 400 | $2.98 to $3.68 |
| 1,200 | $3.12 to $3.53 |

A slice of ten listings can show an average from $1.50 to $5.90 when nothing is wrong. Reporting such a number without its size would invite someone to react to noise. Show the count and an interval, as in [Estimation and Confidence Intervals](/data-ai/confidence-intervals) and [Bootstrap and Resampling](/data-ai/bootstrap), and mark any slice below a minimum size as too small to judge.

## Many Slices, Many False Alarms

Every extra slice is another chance for a harmless fluctuation to look like a problem. We crossed subject, condition and age band to get 95 slices with a median of 11 listings and flagged those whose interval lay wholly above the overall average.

| Test | Slices Flagged |
| --- | --- |
| Real slices, 76 large enough to check | 8 |
| Random slice labels, same sizes, ten tries | 0 to 4, average 1.8 |

The random labels have no real differences by construction, yet about two slices are flagged each time. So of the 8 real flags, perhaps 6 point at something real.

With twice the data, and a median of 23 listings per slice, 13 of 91 were flagged. The cure for false alarms is the one in [Multiple Comparisons](/data-ai/multiple-comparisons): treat a flag as a lead to investigate, not a verdict, raise the bar when you check many slices, and confirm on fresh data.

The flagged slices are not random. In the larger test, four of the five slices with the highest error belong to the subject whose market dropped, which fits the story from [Splitting Data Over Time](/data-ai/time-splits). Patterns across slices carry more weight than any single flag.

## Using Slices in Practice

- Pick the slices before looking at scores, and write them into the release checklist
- Report count and interval beside each slice, and merge or skip slices that are too small
- Set a floor per important slice, such as "no slice error more than 50% above the overall average"
- When a new model is better overall, check that it doesn't make an important slice worse
- Re-run the table on fresh data each month, since slices drift too, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring)

## Key Points

- An average hides small groups that are doing badly
- Choose slices from who could be harmed and which cases are rare but costly
- <u>Report every slice with its size and an uncertainty, because small slices swing widely by chance</u>
- Checking many slices produces false alarms, so treat flags as leads and confirm them
- Compare relative and absolute error, and put slice floors in the release checklist
