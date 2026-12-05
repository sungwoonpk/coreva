> A **time series** is a sequence of measurements in time order, and **forecasting** estimates what comes next. The first steps are to plot the data, find its patterns, and set simple forecasts that any model must beat. A forecast also needs an error measure that suits the data and an honest range, since uncertainty grows with how far ahead you look and depends on the pattern.

The app's team wants to know how many books will sell next month, to plan staff and storage. This part of the book handles data where order matters. [Training, Validation and Test Sets](/data-ai/train-val-test) shuffled rows, and that would destroy exactly what a time series tells us.

## Look at the Data

Our simulated monthly sales run for eight years. The first year's months, January to December:

331, 189, 147, 144, 132, 117, 178, 458, 395, 182, 148, 171

and the yearly totals rise from 2,591 to 4,622. Two patterns are visible: a **trend** upward, and **seasonality** that repeats every 12 months with peaks in August, September and January, when semesters start. A pattern that rises and falls without a fixed period is a **cycle**, which is different from seasonality.

## Baselines Before Models

Hyndman and Athanasopoulos, in their textbook Forecasting: Principles and Practice, list simple methods that serve as benchmarks. We forecast the last 12 months from the 84 before.

| Method | The Forecast Is | MAE | RMSE | MAPE | MASE |
| --- | --- | --- | --- | --- | --- |
| Mean of history | The average of all past months | 126.0 | 204.8 | 24.3% | 3.66 |
| Naive | The last observed value | 125.0 | 202.0 | 24.5% | 3.63 |
| Drift | Last value plus the average change | 125.7 | 203.4 | 24.5% | 3.65 |
| Seasonal naive | The same month last year | 26.5 | 31.4 | 7.4% | 0.77 |

The seasonal naive forecast, one line of code, is about five times more accurate than the others because the data repeats yearly. This is the bar for any model of this series. Choosing a baseline that matches the structure matters, as in [Baselines and Heuristics](/data-ai/baselines).

## Measuring Error

| Measure | Meaning | Watch For |
| --- | --- | --- |
| MAE | Average size of the error | Same units as the data |
| RMSE | Square root of average squared error | Penalizes large misses more |
| MAPE | Average error as a percent of the actual | Infinite or undefined when actual values are zero, extreme when near zero |
| MASE | Error divided by the error of a naive forecast on the training data | Below 1 beats that benchmark |

The textbook points out that percentage errors have the disadvantage of being infinite or undefined if a value is zero, and having extreme values near zero. **MASE**, proposed by Hyndman and Koehler, avoids this and compares across series of different sizes. For seasonal data the scale uses the seasonal naive error. Here that scale is 34.5.

Percentage error also treats over and under forecasts unequally. Forecasting 150 when the truth is 100 is a 50% error, and forecasting 100 when the truth is 150 is 33%, though both miss by 50 books. A model tuned to MAPE therefore tends to forecast low.

## Ranges, Not Only Points

A forecast should say how uncertain it is. A common shortcut for the naive method says the spread grows with the square root of the horizon, which is true for a random walk. We measured the actual spread of naive errors at several horizons on this series.

| Months Ahead | Actual Spread of the Error | Square Root Rule |
| --- | --- | --- |
| 1 | 161 | 161 |
| 3 | 240 | 280 |
| 6 | 206 | 395 |
| 12 | 41 | 559 |

The rule fails badly here. At 12 months ahead the naive forecast compares the same month with itself a year earlier, and the error is small, while the rule predicts a spread fourteen times larger. A forecast range has to come from a model that includes the structure, or from errors measured on held-out periods, as in [Evaluating Forecasts with Backtesting](/data-ai/ts-evaluation).

## Before Modeling

- Plot the series, and plot each season against the others
- Mark known events: a holiday shift, a policy change, a data gap
- Decide the horizon and how often the forecast will be updated
- Check that every input you plan to use will be known at forecast time
- Choose the error measure from the cost of being wrong

## Key Points

- A time series has order, so plot it and look for trend, seasonality and cycles
- Start with simple forecasts, since a seasonal naive baseline can be very strong
- <u>On our series the seasonal naive forecast beat the mean, naive and drift methods by about five times</u>
- MAPE breaks near zero and favors low forecasts, and MASE compares against a naive benchmark
- A range needs a model or held-out errors, since a rule of thumb can be badly wrong
