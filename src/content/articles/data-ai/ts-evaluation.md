> **Backtesting** tests a forecaster by repeatedly standing at a point in the past, forecasting forward using only what was known then, and comparing with what happened. Many starting points are needed, since one can be lucky or unlucky. Random splits are wrong for time series, because they let the model learn from the future it is supposed to predict.

[Exponential Smoothing and ARIMA](/data-ai/ts-models) compared methods. This page shows how such comparisons can mislead and how to make them trustworthy. It applies the ideas of [Splitting Data Over Time](/data-ai/time-splits) to forecasting.

## One Origin Is Not Enough

We forecast the next 12 months from each of 37 different starting months, with the multiplicative Holt-Winters model and with the seasonal naive method, on one series.

| Method | Best Origin | Median Origin | Worst Origin |
| --- | --- | --- | --- |
| Holt-Winters | 0.50 | 0.87 | 2.91 |
| Seasonal naive | 0.55 | 0.91 | 1.56 |

The same model scored from 0.50 to 2.91 depending on where it started. On average Holt-Winters was better. Yet at 41% of the starting points, the seasonal naive method beat it. Someone who tested at one origin could have concluded either way, and a team that reports the single origin where their model won has measured luck.

## Rolling Origin

<figure class="diagram">
<div class="flow">
<div class="node">Fit on months 1 to 48</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Forecast 49 to 60, record errors</div>
</div>
<div class="flow">
<div class="node">Fit on months 1 to 51</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Forecast 52 to 63, record errors</div>
</div>
<div class="flow">
<div class="node">Move the origin and repeat</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Average by horizon</div>
</div>
<figcaption>Each test uses only data before its origin</figcaption>
</figure>

Hyndman and Athanasopoulos call this time series cross-validation, a rolling forecasting origin. Report errors **by horizon**, because the one month and twelve month errors are different problems, and by season, because August may be much harder than June. Decide whether to refit at each origin, as a real system would, and whether the training window grows or slides, as in [Retraining and Continual Learning](/data-ai/continual-learning).

## Leaks That Only Time Series Have

Random k-fold shuffles months, so a model fits on data from after the months it is asked to predict. We built a random forest whose inputs were the month number and the month of the year, and measured it three ways on ten series.

| How It Was Evaluated | Mean Absolute Error |
| --- | --- |
| Random 5-fold cross-validation | 30.5 |
| Rolling origin | 43.2 |
| The next 12 months, which it had never seen | 49.6 |
| Seasonal naive on the same next 12 months | 32.4 |

Random cross-validation promised an error of 30.5, better than the simple benchmark. The real error was 49.6, much worse than it. The random forest can't extrapolate a rising trend, since it predicts averages of what it has seen, and random folds hid this by giving it neighbors on both sides in time. Rolling origin, at 43.2, was far closer to the truth.

Other leaks to watch for:

- **Inputs not known in advance.** Using actual weather or actual price when only a forecast of them exists at forecast time
- **Preprocessing on all data.** Scaling or filling gaps using statistics from the future
- **Revised data.** Training on corrected figures that weren't available then
- **Tuning on the backtest.** Choosing settings on the same origins used to report, as in [Hyperparameter Search and AutoML](/data-ai/hyperparameter-search)

## Judging Ranges

A forecast that gives a range must be checked too. Count how often the actual value falls inside, which is **coverage**: an 80% interval should contain it about 80% of the time. Also check the width, because a range wide enough to contain anything is useless.

The **pinball loss** scores a predicted quantile directly, penalizing the side of the miss by the quantile level, which rewards ranges that are both honest and narrow, related to [Prediction Intervals and Uncertainty](/data-ai/prediction-intervals).

## A Checklist

| Check | Question |
| --- | --- |
| Benchmark | Does it beat seasonal naive across origins? |
| Origins | How many, and how much does the score vary between them? |
| Horizons | Reported separately? |
| Information | Would every input have been known at the time? |
| Intervals | Coverage close to nominal, and not too wide? |
| Cost | Does the error measure match what a wrong forecast costs? |

## Key Points

- Backtesting forecasts from past origins using only information available then
- Scores vary widely with the origin, so average many and report the spread
- <u>Random cross-validation claimed an error of 30.5 where the real one was 49.6, worse than the simple benchmark</u>
- Report errors by horizon and watch for inputs and preprocessing that leak the future
- Check interval coverage and width, not only the point forecast
