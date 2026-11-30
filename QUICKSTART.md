# Quick start

What return did your portfolio earn, and how much of that answer depends on when you set the weights? Work through three closes by hand before opening a dataset. Keep one page with your figures, the weighting rule and one decision you would revisit with real data.

## Check one calculation by hand

**Illustration.** Two hypothetical assets have the closing prices below in pounds per share. Treat the closes as consecutive and assume both assets trade at those prices. There are no dividends, splits or trading costs, and you can trade fractions of a share.

| Close | Asset A | Asset B |
|---|---:|---:|
| Start | £100 | £100 |
| First | £110 | £100 |
| Second | £99 | £110 |

1. Find each asset’s simple return in each period. Divide the later price by the earlier price and subtract one.
2. Start with £100 and allocate half to each asset. Rebalance to equal weights at the first close. Calculate each portfolio return using the weights set at the start of that period. Compound the returns to get the final value.
3. Keep the same initial allocation but hold both positions through the second close. Predict which policy ends with more money and explain why.

<details>
<summary>Worked check</summary>

A earns 10% and then −10%. B earns 0% and then 10%. The rebalanced portfolio earns 5% in the first period. At the first close, £52.50 goes into each asset for the second period, so one asset’s gain offsets the other’s loss. The final value is £100 × 1.05 × 1.00 = £105.

With buy and hold, A’s position is worth £55 at the first close and B’s is worth £50. A therefore has more than half the portfolio just before losing 10%. At the second close the two positions are worth £49.50 and £55, giving £104.50. Compare the two rules with different second-period prices before asking which would have earned more after trading costs.

</details>

## Check it in Python

Paste the example into a Python interpreter or notebook. It uses Python’s standard features, so you can run it as soon as you have Python.

```python
prices = [(100, 100), (110, 100), (99, 110)]
wealth = 100.0

for earlier, later in zip(prices, prices[1:]):
    asset_returns = [end / start - 1 for start, end in zip(earlier, later)]
    portfolio_return = sum(asset_returns) / len(asset_returns)
    wealth *= 1 + portfolio_return
    print(f"Portfolio return: {portfolio_return:.2%}")

print(f"Final value: £{wealth:.2f}")
```

Check for 5.00%, 0.00% and £105.00. Now change A’s final price to £132 and leave the other prices fixed. Predict whether rebalancing still finishes ahead before you rerun the calculation. Check both strategies.

<details>
<summary>Check the changed price</summary>

A now earns 20% in the second period. With equal weights, the portfolio earns 15% over that period and ends at £120.75. Buy and hold ends at £121 because it carries a larger weight in A into the second period. Both results still assume costless trading.

</details>

## Choose your starting point

- **If you study finance**, use a question about returns or portfolio risk to practise working with data in Python. Compare the timing of the weights in the hand calculation with the requirements of Task 1. [Curriculum foundations](CURRICULUM.md#phase-1-foundations-months-13) · [Programming practices](resources/programming-practices.md)
- **If you study computer science**, open the data and measurement chapter and the UK banks lab. Explain which banks appear in the sample, how their returns are measured and whose returns the sample leaves out. [Computer science route](README.md#if-you-study-computer-science)

Use these questions to decide what to review alongside the first task.

| Preparation | What to check |
|---|---|
| Mathematics | Can you work with vectors and matrices, take derivatives and interpret an expectation or variance? |
| Statistics | Can you interpret a regression coefficient and a confidence interval? Review maximum likelihood before fitting a volatility model. |
| Python | Can you load a CSV, sort observations by date and write a function you can check on a small example? |
| Finance | Can you explain a return, a portfolio weight and the purpose of a benchmark? Review derivatives and order execution as the tasks use them. |

## Set up Python

Use the Colab link in a course lab for a browser-based session. For local work with Conda, run the commands below from a terminal.

```bash
git clone https://github.com/quinfer/quantitative-finance-foundations.git
cd quantitative-finance-foundations
conda env create -f environment.yml
conda activate qf-foundations
jupyter notebook
```

Keep your analysis in a separate Git repository. Record the data source, retrieval date, dependency versions and commands needed to rerun it. [Environment specification](environment.yml) · [Version control and testing](resources/programming-practices.md#version-control-with-git)

## Your first week

1. **Move to a small price file.** Choose a few assets with comparable prices. Record the dates, currency, adjustment for dividends and splits, missing prices and which assets left the sample. Check one return by hand at full precision.
2. **Compare portfolios.** Compare an equal-weighted portfolio with another set of weights known before each return period. State when you rebalance. Plot the two cumulative values and explain one difference every reader should be able to trace to the data or weighting rule.
3. **Examine volatility.** Plot a rolling estimate, specify its window in trading days and explain what happens when a large return enters and leaves it. [Time series reading guide](resources/econometric-methods.md#analysis-of-financial-time-series-ruey-s-tsay)
4. **Rerun from the original input.** Compare the figures and save one question about the data or assumptions that you want to investigate.

Extend the portfolio comparison into Task 1. A fixed list of assets supports a result for that list. A historical index reconstruction calls for membership and weights available at each date. When you can explain how your dates and weights produced the series, take that series into the portfolio optimisation task. [Curriculum](CURRICULUM.md) · [Exercise index](exercises/README.md)
