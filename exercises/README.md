# Exercises

Choose a task in the [curriculum](../CURRICULUM.md) and do its first check before you extend it. The right-hand column tells you what to write down for that check. The local guides include starter functions for you to complete. The linked course labs give fuller worked examples.

## Phase 1 practice

| Task | Where to start | First check |
|---|---|---|
| 1. Portfolio returns and performance | [Three closes and a rebalancing rule](../QUICKSTART.md#check-one-calculation-by-hand) | Calculate the first-period return with equal weights. Then suppose A and B have starting market capitalisations of £100 million and £300 million. Compute the value weights and check that the same asset returns now give 2.5%. For real data, document the capitalisations you could observe when you set the weights. |
| 2. Mean–variance optimisation | [Two-asset optimisation](../resources/mathematical-foundations.md#exercise-3-portfolio-optimisation-using-matrix-notation) | Under full investment and long-only weights, find the minimum-variance allocation. Check for 87.5% in A before you add a target return. |
| 3. GARCH estimation | [One variance update](../resources/econometric-methods.md#exercise-1-garch-model-estimation-and-diagnostics) · [Volatility lab](https://financialdatascience.co.uk/labs/lab04_volatility_homework.html) | Check the recursion by hand, then use the lab's simulated return series to compare fitted and generating parameters. Keep the return and variance units beside your output. |

## Phase 2 practice

| Task | Where to start | First check |
|---|---|---|
| 4. Volatility forecasts | [Volatility lab](https://financialdatascience.co.uk/labs/lab04_volatility_homework.html) · [Forecast timing](../resources/econometric-methods.md#what-your-comparison-can-establish) | Mark the date of the first evaluation return. Show which returns each model could use to forecast its variance. Compare a GARCH forecast and a rolling-variance benchmark using the same target dates, variance proxy and loss before adding models. |
| 5. Cointegration and pairs trading | [Course chapter on cointegration](https://financialdatascience.co.uk/chapters/time_series.html#cointegration) · [Tsay’s reading guide](../resources/econometric-methods.md#analysis-of-financial-time-series-ruey-s-tsay) · [Engle–Granger test in statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html) | For a synthetic pair priced at £203 and £101 per share, compute the spread on one share of the first asset against two shares of the second. It is £1. With a longer series, estimate your hedge ratio in the training sample and carry it forward to the first test date. State the test's null of no cointegration and the assumptions on the price series. |
| 6. Regularised return prediction | [Time-ordered validation](../resources/econometric-methods.md#exercise-2-cross-validation-for-time-series) · [Regularised regression](../resources/econometric-methods.md#exercise-3-regularised-regression-for-return-prediction) | Mark one fitting date and the last outcome available on that date. Give the ordinary least squares and regularised models the same test rows before comparing the errors. |

## Phase 3 practice

| Task | Where to start | First check |
|---|---|---|
| 7. Spreads and liquidity | [Match a synthetic buy and sell to quotes](../resources/market-microstructure.md#exercise-1-measuring-transaction-costs) | Write down the initial and later midpoint for each trade. Check the sign on the sell before you move to market data. |
| 8. Optimal execution | [Compare execution schedules](../resources/market-microstructure.md#exercise-2-optimal-execution-implementation) | In the equal-slice example, verify the shares traded in each interval and the inventory left at the end. Then explain how a change in the cost of carrying inventory could change the schedule. |
| 9. Order book simulation | [Fill one market order](../resources/market-microstructure.md#exercise-3-limit-order-book-simulation) | Check how many shares fill at each price level and compute the average price. Change the quantity at the best ask and trace the new fills. |

## Phase 4 projects

| Project | Where to start | First output |
|---|---|---|
| Systematic equity strategy | [Compare an equity signal with a benchmark](../resources/advanced-topics.md#systematic-equity-strategy) · [Backtesting lab](https://financialdatascience.co.uk/labs/lab10_backtesting.html) | Put gross return, turnover and net return for the two rules in one table on the same dates. Vary costs and record whether the ranking changes. |
| Microstructure study | [Set up a study you can reproduce](../resources/advanced-topics.md#microstructure-study) | Write down the question, data requirements and the rule for matching a trade to a quote. Check one result by hand before collecting or simulating a larger sample. |
| Reproducible research pipeline | [Build and rerun one stage](../resources/advanced-topics.md#reproducible-research-pipeline) · [First runnable test](../resources/programming-practices.md#run-your-first-test) | Give another reader an input, the command to run and the expected result. Ask them to rerun that stage before you add another. |

For each task, keep the question, data, timing assumptions, code and results together. Include a hand calculation or validation check and the commands for reproducing the figures. If you use synthetic or substitute data, state what that choice lets you check. [Assess your work](../CURRICULUM.md#assess-your-work) · [Reading guides](../resources/)
