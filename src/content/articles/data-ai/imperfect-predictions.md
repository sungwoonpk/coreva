> A model's output is a guess, and some guesses will be wrong. **Designing around imperfect predictions** means deciding in advance how the product shows a guess, how a person corrects it, what it does when the model is unsure, and what the user sees when it fails. The goal is that a wrong prediction costs little and teaches the system something.

[Aligning Model Metrics with Goals](/data-ai/metric-alignment) asked whether a better score gives a better outcome. This page asks the next question: what should the product do with the score it has? Even the price model with the lowest error was off by more than $10 for about 1 in 16 listings. A design that assumes every suggestion is right will let that 1 in 16 hurt somebody.

## Choosing How Much to Trust the Model

The same prediction can sit in a product in very different roles. The more the product relies on it, the less room there is for mistakes.

| Role of the Prediction | Example in the App | Cost of a Wrong One |
| --- | --- | --- |
| Shown as information | "Similar books sold for about $24" | Small, the seller judges it |
| A default the user can change | The price field is pre-filled with the suggestion | Small, if changing is easy |
| Needs a confirmation | "Post at $24?" | Small, plus a click |
| Applied automatically | The price is set with no review | Large, and nobody notices |

The price suggestion belongs in the second row. A seller sees a number and a reason and can type another.

Microsoft Research's guidelines for human-AI interaction, published in 2019 and evaluated with 49 design practitioners on 20 products, state 18 rules for designs like this. Among them are making clear how well the system can do what it does, and supporting efficient correction.

## Showing Uncertainty

A single number looks more certain than it is. A range says how sure the model is. We trained two extra models to predict the 10th and 90th percentile of the sold price, which should give a range that holds the sold price 80% of the time.

| Interval | Share of Sold Prices Inside, on Later Months |
| --- | --- |
| Percentile models, nominal 80% | 56.9% |
| Same, widened by $1.74 using the latest two months of sales | 79.3% |

The first interval looked right on the data it was built from and failed on the future: it covered 57% of later sales, not 80%, because prices had drifted. A product that shows "likely between $20 and $29" has made a promise, and a promise built from old data breaks silently.

The second row widens the range using recent sales the model hadn't trained on, in the spirit of conformal prediction, and restores the coverage. [Prediction Intervals and Uncertainty](/data-ai/prediction-intervals) covers how intervals work, and [Splitting Data Over Time](/data-ai/time-splits) shows why only later data can check them.

## Knowing When Not to Answer

A model can also decline. If the range is wide, the model doesn't know, and showing nothing may be better than showing a bad guess. We showed the suggestion only when the interval was narrow:

| Share of Listings Given a Suggestion | Average Error of Those | Within $5 of the Sold Price |
| --- | --- | --- |
| 100% | $3.45 | 76% |
| 90% | $2.89 | 81% |
| 80% | $2.57 | 85% |
| 70% | $2.27 | 88% |
| 50% | $1.67 | 96% |

Each row trades coverage for accuracy. Suppressing the least certain tenth of suggestions brings the average error of the rest from $3.45 to $2.89 and raises the share within $5 from 76% to 81%.

The product still needs something for the listings that get no suggestion, such as a message that the book is unusual with a link to recent sales of similar books. A model that abstains without a plan for the user only moves the problem.

## When the Model Is Down or Surprised

| Situation | Reasonable Design |
| --- | --- |
| Model service fails or times out | Show the form with no suggestion, or the rule based one |
| Inputs are outside what the model has seen | Say so and widen the range |
| Suggestion looks absurd, such as $2,000 | Check it with a sanity rule before showing it |
| The user changes the suggestion a lot | Keep the change, it is data |

Checks like these are plain code around the model. They are cheap and catch the worst errors, a habit from [Timeouts, Retries and Backoff](/system-design/timeouts-retries) and [Load Shedding and Graceful Degradation](/system-design/load-shedding) applied to a model.

## Making Errors Useful

Every correction is a label. When a seller overrides the suggestion and the book later sells, the final price is a fresh example of what the model should have said, and the size of the override is a signal of where it is weak. Log what was suggested, what the user did and what happened, and the product teaches the next version.

Two cautions apply. The user's final price is shaped by the suggestion they saw, which biases that data, and [Technical Debt in ML Systems](/data-ai/ml-technical-debt) returns to this feedback loop.

## A Checklist

- Say what the prediction is for and how wrong it may be, in words the user understands
- Make correcting it as easy as accepting it
- Show a range when the model's uncertainty matters, and check that the range is honest on recent data
- Decide what happens when the model abstains, is slow or is unavailable
- Record what the model said and what the user did

## Key Points

- A prediction is a guess, so the product must decide how much weight it gets
- A default the user can change is the safest way to use a suggestion
- <u>An interval is a promise, and one fitted to old data can be badly wrong on new data</u>
- Declining to answer trades coverage for accuracy and still needs a plan for the user
- Log what the model said and what the user did, so errors become training data
