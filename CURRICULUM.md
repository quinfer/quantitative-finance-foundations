# Quantitative finance curriculum

Start by explaining where a portfolio return came from. You will then ask how much of what you observe is predictable, what it would cost to trade on a forecast and how the evidence changes when you try many models. By the end, you should be able to state a financial question, choose a method that answers it and give someone else the information they need to reproduce your result.

The four phases give an indicative twelve-month plan for self-study. For each task, identify the question and do a small check first. Read the section you need, implement the method and write down what the result supports under the assumptions you used. The exercise index links each task to a place to practise. [Quick start](QUICKSTART.md) · [Exercise index](exercises/README.md) · [Research papers by phase](papers/essential-readings.md#6-connecting-papers-to-curriculum-phases)

## Phase 1: Foundations (months 1–3)

Begin with the return and rebalancing check in the quick start, then check the variance of a two-asset portfolio as you prepare for optimisation. Use Strang to work through vectors, projections and matrix decompositions as you calculate portfolio risk. Use Resnick to study expectation and convergence alongside simulation. Read Shreve on probability spaces and conditional expectation when you are ready for continuous-time models. Use McKinney to organise price data in pandas and consult Slatkin as you turn repeated notebook steps into functions. [Mathematics](resources/mathematical-foundations.md) · [Programming](resources/programming-practices.md)

1. **Portfolio returns and performance.** Compare equal-weighted and value-weighted equity portfolios. Start with the same assets and returns under both weighting rules. For value weights, use market capitalisations available when you set the weights. A historical index replication also calls for membership available at each date. If you have only prices for a fixed list, use equal or specified weights for your first comparison and state what further data you need for the value-weighted version. Document corporate actions and missing observations, then report rolling volatility and Sharpe ratios with their frequency and assumptions.
2. **Mean–variance optimisation.** Build an efficient frontier and compare it under long-only and leverage constraints. Change the estimated means or covariance matrix and show how the weights respond. Compare a simple case with a library implementation.
3. **GARCH estimation.** Fit a GARCH(1,1) model to equity index returns by maximum likelihood. Compare your estimates with a library using the same return scaling, mean specification, innovation distribution and initial variance. Investigate any difference before using the model to forecast.

Before moving on, hand-check one portfolio return using the weights known at the start of that period. Show what changed when you altered a data or modelling choice. [Start each foundation task](exercises/README.md#phase-1-practice)

## Phase 2: Econometric methods (months 4–6)

Distinguish a forecasting question from a causal question. Tsay gives you models for dependence in returns and volatility. Read the linear and conditional volatility chapters first, then the cointegration section for Task 5. Use Angrist and Pischke to study how institutional details can support a causal comparison, such as an evaluation of a change in trading rules. Read Hastie, Tibshirani and Friedman on regularisation and model assessment before selecting a return forecasting model. [Econometric methods](resources/econometric-methods.md)

4. **Volatility forecasts.** Compare GARCH, exponential GARCH and GJR-GARCH forecasts for several assets. Hold the forecast horizon and evaluation sample fixed. Choose a volatility proxy and loss function, such as QLIKE with an appropriate proxy, and explain what the comparison can establish.
5. **Cointegration and pairs trading.** Test whether a pair of securities has a stable long-run relationship. Form the rule on a training period, test it on later observations and state the costs, rebalancing dates and risk limits. Explain separately what the cointegration test says and what the trading result says.
6. **Regularised return prediction.** Compare ridge, lasso and elastic net with ordinary least squares. Use time-ordered validation for tuning and a later test sample for evaluation. When several assets share a forecast date, keep those rows together when you split the data. At each fitting date, use outcomes already observed and fit any scaling within the training data. Compare forecast errors on the same test rows.

Before moving on, give a timeline that separates fitting, tuning and evaluation on later data. Say what the forecast comparison measures. If you also make a causal claim, state the identifying assumption and explain which parts of it the data can help you assess. [Start each econometrics task](exercises/README.md#phase-2-practice) · [Comparison and inference](resources/econometric-methods.md#what-your-comparison-can-establish)

## Phase 3: Market microstructure (months 7–9)

A strategy trades at prices shaped by spreads, available depth and the response of other traders. Use O'Hara to understand how trading arrangements and private information affect prices. Read Hasbrouck to connect those mechanisms to trades and quotes, then use Cartea, Jaimungal and Penalva to study execution and inventory risk. [Market microstructure](resources/market-microstructure.md)

7. **Spreads and liquidity.** Use trades and quotes for liquid equities to compare quoted, effective and realised spreads. Record how you match a trade to a quote and how far ahead you measure the realised spread. Check the data requirements before committing to the exercise.
8. **Optimal execution.** Implement the Almgren–Chriss model and compare it with schedules based on time or market volume. Show how the comparison changes with order size and assumptions about impact.
9. **Order book simulation.** Build a small limit order book and test a market-making rule. Measure inventory exposure and investigate how fill assumptions and adverse selection affect simulated results.

Before moving on, reproduce the three spread measures on one trade. Check whether your data support the timestamps, trade direction and quote depth you need. State which costs come from observed trades or quotes and which enter through a modelling assumption. [Start each microstructure task](exercises/README.md#phase-3-practice)

## Phase 4: Advanced applications (months 10–12)

Bring prediction, portfolio construction and trading costs into one study. Read Ang on factor investing, then consult López de Prado on sample weights, cross-validation and backtesting as your design requires. Use the chapters in Jurczenko's edited volume that match your data or estimation problem. The annotated papers provide comparisons for factor models, machine learning and the effect of searching many specifications. [Advanced topics](resources/advanced-topics.md) · [Essential readings](papers/essential-readings.md)

1. **Systematic equity strategy.** Define a factor signal, portfolio rule and benchmark. Fix the evaluation design, record the alternatives you try and show whether the result survives transaction costs and changes in assumptions.
2. **Microstructure study.** Formulate a question you can answer with trades, quotes or order book data you can access. Explain what the design identifies, quantify uncertainty and report the result in a short paper or technical report.
3. **Reproducible research pipeline.** Build a workflow from data acquisition through backtesting to reporting. Give a reader the inputs, dependencies and commands needed to reproduce the result. Ask a second person to rerun it and document any discrepancies.

Choose one project and complete its first output before you extend it. [Start your project](exercises/README.md#phase-4-projects)

## Assess your work

For each task, keep the question, inputs, code and results together. Report the magnitude of the result in financial units as well as its statistical uncertainty. Explain which assumptions matter, what happened when you changed them and what the evidence still leaves open. For a strategy search, record the rules you tried so that readers can tell how the reported rule was selected.

Use the same standard when reading new research. Start with one finding and try to reproduce its calculation where the inputs are available. If you use a different sample or simpler implementation, state that choice and describe the comparison you can make. [How to read and reproduce a paper](papers/essential-readings.md#implementation-and-replication-strategy)
