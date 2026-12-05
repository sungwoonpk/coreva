> **Exponential smoothing** forecasts from a weighted average of the past that favors recent values, with extra parts for trend and season. **ARIMA** models the relationship between a value and its past values and past errors, after differencing the series to remove trends. Both are decades old, run in seconds, and remain strong benchmarks for forecasting a single series.

[Trend, Seasonality and Decomposition](/data-ai/ts-decomposition) separated the series into parts. These two families forecast it by modeling those parts. This page explains each idea in plain terms and compares them on the textbook sales.

## Exponential Smoothing

The simplest form keeps a single level and updates it with each new value:

new level = α × latest value + (1 − α) × old level

The forecast is the level. The parameter α between 0 and 1 sets how fast old data is forgotten. Unrolling the update shows that the forecast is a weighted average of all past values, with weights falling by a factor of (1 − α) each step back.

| α | Weights on the Last Five Values | Share of Total Weight in Those Five |
| --- | --- | --- |
| 0.1 | 0.10, 0.09, 0.081, 0.073, 0.066 | 41% |
| 0.5 | 0.50, 0.25, 0.125, 0.062, 0.031 | 97% |
| 0.9 | 0.90, 0.09, 0.009, 0.001, 0.000 | 100% |

A small α smooths heavily and reacts slowly. A large α chases the latest value. Hyndman and Athanasopoulos note that this family was proposed in the late 1950s and has motivated some of the most successful forecasting methods.

**Holt's** method adds a trend that is smoothed too, and **Holt-Winters** adds seasonality with its own smoothing. The seasonal part can be additive, preferred when seasonal swings are roughly constant, or multiplicative, preferred when they change in proportion to the level. Our fitted multiplicative model had α = 0.54 for the level, 0.26 for the trend, and 0 for the season, meaning it found no change worth tracking in the seasonal pattern.

## ARIMA

ARIMA stands for autoregressive, integrated, moving average.

- **Autoregressive** part: today depends on the previous values
- **Integrated** part: **differencing**, subtracting the previous value, removes trends so that the series is **stationary**, meaning its statistical behavior doesn't depend on when you look
- **Moving average** part: today depends on previous forecast errors

A seasonal version, **SARIMA**, adds the same three parts at the seasonal lag, here 12 months. The orders are written (p, d, q) for the ordinary parts and (P, D, Q) with period 12 for the seasonal ones. We used a model on the log of sales with one autoregressive term, one seasonal difference and one seasonal moving average term. Logs turn the multiplicative season into an additive one.

## A Comparison

We made five simulated series and forecast the next 12 months from many starting points, every 3 months from the fifth year on, refitting each time. Errors are MASE, where 1 is the error of the seasonal naive method on the training history.

| Method | 1 Month Ahead | 3 Months | 6 Months | 12 Months | All Horizons |
| --- | --- | --- | --- | --- | --- |
| Seasonal naive | 1.20 | 1.24 | 1.17 | 1.17 | 1.15 |
| Holt-Winters, additive season | 1.03 | 1.28 | 1.22 | 1.03 | 1.13 |
| Holt-Winters, multiplicative season | 0.74 | 0.89 | 0.93 | 0.94 | 0.88 |
| Seasonal ARIMA on log sales | 0.74 | 0.82 | 0.81 | 0.88 | 0.87 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Forecast error across all horizons by method">
<div class="hbar"><span>Seasonal naive</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">1.15</span></div>
<div class="hbar"><span>Additive Holt-Winters</span><span class="track"><span class="fill" style="--w: 98%"></span></span><span class="value">1.13</span></div>
<div class="hbar"><span>Multiplicative Holt-Winters</span><span class="track"><span class="fill" style="--w: 77%"></span></span><span class="value">0.88</span></div>
<div class="hbar peak"><span>Seasonal ARIMA</span><span class="track"><span class="fill" style="--w: 76%"></span></span><span class="value">0.87</span></div>
</div>
<figcaption>Lower is better. Choosing the right form of season mattered more than the family of model</figcaption>
</figure>

The two well specified models are close, 0.88 and 0.87, and both beat the seasonal naive benchmark by about a quarter. The additive version of the same Holt-Winters method barely improved on it. That is the form from the previous page: the swings multiply, so an additive season is wrong. Some of the ARIMA fits on the shortest histories warned that the optimizer had not converged, which is worth checking in real use.

The ARIMA model also provides ranges. Its 80% intervals contained 85% of actual values across all horizons, 82% one month ahead and 85% twelve months ahead, slightly wider than needed.

## Choosing

| Situation | Try First |
| --- | --- |
| Clear trend and season, few series | Holt-Winters or SARIMA |
| Residuals still autocorrelated after smoothing | ARIMA terms |
| Many related series and rich inputs | A learned model across series, compared with these |
| Very short history | Seasonal naive or simple smoothing |
| Known causes, such as price or promotions | Regression with ARIMA errors |

Whatever is chosen, these classical models are the benchmark to beat, and they are cheap. A complex model that doesn't beat them has no claim. Evaluation by backtesting is the subject of [Evaluating Forecasts with Backtesting](/data-ai/ts-evaluation).

## Key Points

- Exponential smoothing is a weighted average that favors recent values, extended with trend and season
- ARIMA relates a value to past values and errors after differencing to stationarity
- <u>Getting the form of the season right mattered more than the choice of family: additive Holt-Winters barely beat the naive benchmark</u>
- Both strong models beat the seasonal naive method by about a quarter
- Check residuals, convergence and interval coverage, not only the point error
