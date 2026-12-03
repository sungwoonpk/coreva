> **Error analysis** is reading a model's mistakes to find out why they happen, then fixing the cause with the largest payoff. Averages say how wrong a model is, and the individual errors say where and why. It is the cheapest way to improve a model, and it often points at a missing input instead of a missing algorithm.

[Baselines and Heuristics](/data-ai/baselines) ended with a surprise: the biggest gain came from a column. This page shows how a team finds such a column. Suppose the first draft of the price model had only list price, age, condition and subject. Its average error on later months was $7.53 on 1,200 listings. What now?

## Start With the Tail, Not the Average

A common first move is to slice the error by every column that already exists. We did that for the draft:

| Slice | Average Error |
| --- | --- |
| Six subjects | $5.81 to $9.54 |
| Four conditions | $6.93 to $8.20 |
| Four age bands | $5.90 to $8.38 |
| List price under $50, $50 to $100, over $100 | $3.04, $6.01, $11.17 |

Nothing stands out except that expensive books have larger dollar errors, which is expected, since an error of 10% costs more on a $200 book. The columns the model already has carry no news. The cause is something it can't see, and a table of known columns can't reveal that.

So read examples. Sort the errors by size and look at the 50 listings where the model suggested far too much, and the 50 where it suggested far too little.

| The 50 Listings Where the Model Was... | Average Error | Had a Newer Edition Out |
| --- | --- | --- |
| Too high, the largest over-predictions | +$23.59 | 100% |
| Too low, the largest under-predictions | −$23.98 | 0% |
| All listings, for comparison | | 28% |

Every one of the worst over-predictions was a book whose publisher had released a newer edition, and none of the worst under-predictions was. The model was averaging two kinds of book and getting both wrong: too high for those with a newer edition, too low for the rest. This pattern needs no statistics, only a person reading 100 rows and asking what they have in common.

## Size the Prize Before Fixing It

Not every pattern is worth chasing. Estimate how much the error could fall:

- **The group is large**: 28% of listings had a newer edition
- **The errors are consistent**: the difference between the two groups' average bias was about $14.60
- **The fix is cheap**: a flag from the publisher's catalog

The group means alone account for 47% of the squared error, so this one cause was worth about half the problem. Compare that with a fix that touches 1% of listings: even if it removed those errors completely, the average would barely move. Rank candidate fixes by the share of error they could remove divided by the effort they need.

## Fix and Measure Again

We added the flag as an input and retrained on the same data:

| Model | Average Error | Error on Books With a Newer Edition | Error on the Rest |
| --- | --- | --- | --- |
| Draft | $7.53 | $8.65 | $7.08 |
| With the new edition flag | $3.26 | $1.47 | $3.96 |

The average fell by 57%. Zinkevich's "Rules of Machine Learning" has a rule with this title: "Look for patterns in the measured errors, and create new features." What we did is that rule in action. A new feature should earn its place by shrinking a measured error group, and the next round of analysis tells you whether it did.

## Round Two

The new model has its own worst cases. We repeated the reading, and now 86% of the 50 largest over-predictions were from a single subject, the one whose value dropped after a new edition wave in month 18. Its bias was +$5.12 against about −$2 for the others. That's the market change from [Splitting Data Over Time](/data-ai/time-splits), now visible as an error group.

Here the cause isn't a missing column. The relationship itself moved, and only a quarter of the training listings for that subject came from after the move. A cheap test was to train on the last 12 months only. The average error fell to $2.87, and the subject's bias fell to +$3.72. That's an improvement but not a cure, and it leads to [Data Distribution Shifts](/data-ai/distribution-shift) and [Retraining and Continual Learning](/data-ai/continual-learning).

## A Routine

| Step | What to Do |
| --- | --- |
| 1. Collect | Save inputs, predictions and true outcomes for a recent test set |
| 2. Sort | Look at the largest errors in both directions, 50 to 100 rows |
| 3. Name | Write down what the rows share, in plain words |
| 4. Count | Check how common each pattern is and how much error it holds |
| 5. Choose | Fix the pattern with the best payoff, a feature, more data of that kind, a label fix or a rule |
| 6. Re-measure | Check that the group's error fell and nothing else rose |

Errors can come from the data too. If a few "mistakes" turn out to be wrong labels, as in [Label Noise and Weak Supervision](/data-ai/weak-supervision), the fix belongs in the labels. Keep a log of patterns found and fixes tried, because the same ones return.

## Key Points

- Averages say how wrong the model is, and the individual errors say why
- Slicing by columns the model already has can miss a cause that lies in a column it lacks
- <u>Read the largest errors in both directions, and look for what the rows share</u>
- Estimate how much error a pattern holds before spending effort on it
- Re-measure after each fix, since the next round of errors shows what is left
