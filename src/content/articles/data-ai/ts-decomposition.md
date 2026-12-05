> **Decomposition** splits a time series into a slowly changing trend, a repeating seasonal pattern and a remainder. It helps you see what is happening, compare months fairly and spot unusual points. The pattern can add to the trend or multiply it, and choosing correctly, often by taking logarithms, matters for everything that follows.

[Forecasting Basics](/data-ai/ts-basics) showed that sales rise over the years and peak at the start of each semester. A manager who sees August sales fall 60% in September needs to know whether that is the season or a problem. Splitting the series answers this.

## Three Parts

- **Trend and cycle**: the level and its slow changes
- **Seasonal**: the pattern that repeats with a fixed period, here 12 months
- **Remainder**: whatever is left, noise and unusual events

Hyndman and Athanasopoulos write two forms. **Additive**: value = trend + season + remainder. **Multiplicative**: value = trend × season × remainder. The additive form suits seasonal swings of roughly constant size. When the swings grow with the level, the multiplicative form fits, and taking logarithms turns it into an additive one.

## Which Form Is Ours

In our series the gap between the best and worst month was 340 books in the first year and 561 in the eighth, growing with the level. We decomposed the series with **STL**, a method that uses local smoothing to estimate both parts, and measured the size of the seasonal swing in each form.

| Form | Seasonal Swing, Year 1 | Seasonal Swing, Year 8 | Remainder Spread, First 4 Years | Last 4 Years |
| --- | --- | --- | --- | --- |
| On raw sales | 331 books | 561 books | 18.0 | 24.9 |
| On log sales | 1.34 | 1.28 | 0.049 | 0.061 |

On the raw scale the swing grew by 70% and the noise grew with it. On the log scale both stay nearly constant, so a single seasonal pattern describes all eight years. The log decomposition is the right one.

## What the Parts Show

From the log decomposition, converted back to factors, the last year's pattern is:

<figure class="chart">
<div class="hbars" role="img" aria-label="Seasonal factors by month">
<div class="hbar"><span>January</span><span class="track"><span class="fill" style="--w: 77%"></span></span><span class="value">1.68</span></div>
<div class="hbar"><span>February</span><span class="track"><span class="fill" style="--w: 41%"></span></span><span class="value">0.90</span></div>
<div class="hbar"><span>June</span><span class="track"><span class="fill" style="--w: 28%"></span></span><span class="value">0.60</span></div>
<div class="hbar peak"><span>August</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">2.18</span></div>
<div class="hbar"><span>September</span><span class="track"><span class="fill" style="--w: 93%"></span></span><span class="value">2.03</span></div>
<div class="hbar"><span>November</span><span class="track"><span class="fill" style="--w: 35%"></span></span><span class="value">0.76</span></div>
</div>
<figcaption>Factors multiply the trend. August sells about twice the trend level and June about 60%</figcaption>
</figure>

The trend rises from 195 at the start to 363 at the end. Dividing each month by its seasonal factor gives the **seasonally adjusted** series, which for the last four months is 350, 348, 360, 370, a steady rise. The raw values for the same months were 710, 329, 273, 323, which look like collapse after a peak. The adjusted series tells the real story: demand is growing.

## Finding the Unusual

An anomaly shows up in the remainder, once trend and season are removed. We inflated one June by 60%. Its raw value, 306, looks ordinary beside a series whose peaks reach 776, so a threshold on raw sales would miss it. In the remainder of a **robust** STL, which down-weights unusual points while estimating the pattern, that month was 14 robust standard deviations out.

| Decomposition | Remainder at the Inflated Month |
| --- | --- |
| STL without robustness | +47% |
| Robust STL | +70% |

Without robustness, the spike leaked into the seasonal and trend estimates and looked smaller. Using a threshold of 4 robust standard deviations, the robust version flagged that month and three others that we hadn't changed, so a flag is a prompt to look and not proof. The same idea supports monitoring in [Monitoring AI Systems in Production](/system-design/ai-monitoring) and [Alerting and Dashboards](/system-design/alerting).

## Cautions

- The ends of a series are estimated less reliably than the middle, because there is less data on one side
- A season that changes shape over time needs a method that lets it change, which STL allows with a window setting
- Several seasons at once, such as day of week and time of year, need a method for multiple periods
- Events such as exams that move between months should be modeled as events, not left to the season

## Key Points

- A series can be split into trend, season and remainder, added or multiplied
- Use logs when the seasonal swing grows with the level
- <u>Seasonally adjusted values showed steady growth where raw values looked like a collapse after August</u>
- Look for anomalies in the remainder of a robust decomposition, and treat each flag as a lead
- Season shape, several periods and moving events need extra care
