# Advanced Topics in Quantitative Finance

A better return forecast can lead to a worse strategy if it trades too often. To evaluate a new signal, follow it from the data available at the decision date through portfolio weights, trading costs and later outcomes. Use the readings below to decide which comparison can tell you whether the signal adds value. [Advanced applications in the curriculum](../CURRICULUM.md#phase-4-advanced-applications-months-1012)

## Preparation

Begin here once you can build a simple factor or forecasting benchmark, evaluate it on later observations and explain how execution affects the result. Use the [econometrics guide](econometric-methods.md) to review validation or the [market microstructure guide](market-microstructure.md) to review implementation costs.

## Core Resources

### Advances in Financial Machine Learning (Marcos López de Prado)

Choose the chapters that address your design. Start with sample weights and cross-validation if outcome windows overlap. Use the backtesting chapters to compare ways of evaluating a strategy. [Publisher's contents](https://catalogimages.wiley.com/images/db/pdf/9781119482086.toc.pdf)

**Chapter 1: Financial Machine Learning as a Distinct Subject**
- Why finance differs from other ML applications
- Common mistakes and how to avoid them

**Chapter 2: Financial Data Structures**
- Tick, volume, and dollar bars
- Information-driven sampling
- Why standard time bars often suboptimal

**Chapter 3: Labeling**
- Triple-barrier method
- Fixed-time horizon problems
- Meta-labeling approach

**Chapter 4: Sample Weights**
- Addressing sample overlap
- Uniqueness and decay
- Implementation details

**Chapter 7: Cross-Validation in Finance**
- Why standard k-fold CV fails
- Purging and embargo for overlapping or nearby observations

**Chapter 10: Bet Sizing**
- From probability to position sizing
- Dynamic bet sizing

**Chapter 11: The Dangers of Backtesting**
- Why a good-looking backtest can mislead
- The effect of strategy selection on the reported result

**Chapter 12: Backtesting through Cross-Validation**
- Walk-forward analysis and cross-validation
- Combinatorial purged cross-validation

Start with a time-ordered comparison. If return labels overlap the evaluation window, compare the result when you exclude those training labels. Chapter 7 discusses purging and embargo. Chapter 12 discusses combinatorial purged cross-validation. Bailey and colleagues estimate the probability of backtest overfitting by comparing the rankings of candidate strategies across complementary partitions. Use the annotated papers and course lab to distinguish those questions. [Backtest overfitting readings](../papers/essential-readings.md#42-backtest-overfitting-and-cv) · [Backtesting lab](https://financialdatascience.co.uk/labs/lab10_backtesting.html)

**Complementary resource**: López de Prado's papers provide additional detail on specific topics. His website includes code examples and presentations.

### Machine Learning for Asset Managers (Marcos López de Prado)

Would a different covariance estimate change your portfolio weights enough to matter? Read Chapters 2 and 7, then apply both estimates to the same returns. Use Chapter 8 when you want to examine what happens if you search for the best rule using the evaluation sample. [Cambridge contents](https://assets.cambridge.org/97811087/92899/toc/9781108792899_toc.pdf)

### Asset Management: A Systematic Approach to Factor Investing (Andrew Ang)

Start with Chapters 6 and 7 in Part II for factor theory and the sources of factor risk. Follow an equity example in Chapter 8 into the portfolio choices in Chapter 14. When you build a factor portfolio, write down the exposure you want and the benchmark you will use to measure it. Chapter 3 in Part I helps connect those choices to an investor's objectives. [Oxford contents](https://academic.oup.com/book/3342) · [Factor investing lab](https://financialdatascience.co.uk/labs/lab09_factor_replication.html)

### Machine Learning in Finance: From Theory to Practice (Dixon, Halperin & Bilokon)

Choose the reading by the decision you need to make. Part I uses cross-sectional data, with chapters on Bayesian regression, neural networks and interpretability. Part II develops methods for sequences. Start there if you are asking what the order and timing of your observations contribute to a forecast. Part III is about sequential decisions, including reinforcement learning. Use it when the action changes inventory, costs or the next decision you face. [Springer contents](https://link.springer.com/book/10.1007/978-3-030-41068-1)

### Empirical Asset Pricing: The Cross Section of Stock Returns (Bali, Engle & Murray)

Use Section 10.7 to set up a three-factor comparison and Sections 11.5–11.6 to ask what changes when you add momentum. Keep the assets and evaluation dates fixed for your first comparison. Use Chapter 13 if your question asks whether liquidity helps explain differences in returns across stocks. [Wiley contents](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/empirical-asset-pricing-978-1-118-09504-1)

## Supplementary Resources

### Machine Learning for Asset Management: New Developments and Financial Applications (Jurczenko, ed.)

Read Chapter 1 if you need to distinguish forecasting market returns over time from ranking stocks at a date. Chapter 3 compares the statistical and economic performance of sparse predictive regressions. Chapter 11 studies trading costs when orders may be crowded. Pick one comparison and list the data, timing assumptions and benchmark you would need to reproduce it. [Wiley contents](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119751182)

### Quantitative Momentum (Wesley Gray & Jack Vogel)

**Purpose**: Practitioner treatment of momentum strategies, covering implementation, enhancements, and portfolio construction.

**Key topics**:
- Momentum measurement alternatives
- Interaction with other factors
- Risk management for momentum
- International momentum

**When to use**: When implementing momentum strategies. More practitioner-oriented than academic treatments, with attention to implementation details.

### Expected Returns (Antti Ilmanen)

**Purpose**: Comprehensive treatment of return sources across asset classes from practitioner-researcher at AQR Capital Management.

**Key topics**:
- Historical returns across asset classes
- Return sources: static premia, dynamic strategies, alpha
- Value and momentum everywhere
- Carry trades across markets

**When to use**: Reference for understanding return sources across asset classes. Broader than equity focus, covering fixed income, commodities, currencies, and alternatives.

### Efficiently Inefficient (Lasse Heje Pedersen)

**Purpose**: Accessible treatment of market efficiency and limits to arbitrage, covering factor investing, high-frequency trading, and hedge fund strategies.

**Key topics**:
- Market efficiency and inefficiency
- Value, momentum, and carry strategies
- High-frequency market making
- Hedge fund performance

**When to use**: Accessible introduction to systematic strategies across asset classes. Less technical than academic treatments but more rigorous than popular finance books.

## Alternative Data in Finance

Alternative data—satellite imagery, credit card transactions, web scraping, social media sentiment—increasingly used in quantitative strategies. Key considerations:

### Data Quality and Validation

**Survivorship and backfill bias**: Many alternative data vendors provide "history" that wasn't actually available in real time. Always verify data availability dates.

**Signal stability**: Does relationship persist out-of-sample? Alternative data often undergoes structural breaks as markets adapt.

**Legal and ethical considerations**: Not all data acquisition methods are legal or ethical. Understand data provenance and usage restrictions.

### Implementation Challenges

**Data preprocessing**: Alternative data often require substantial cleaning, normalisation, and feature engineering before being useful.

**Latency considerations**: How quickly does data become available? Historical relationships may not be exploitable with realistic latency.

**Cost-benefit analysis**: Alternative data can be expensive. Does signal strength justify cost? Can simpler, cheaper data achieve similar results?

### Evaluation Standards

Apply same rigour as traditional factors:
- Proper out-of-sample testing
- Realistic transaction costs
- Multiple testing adjustment
- Economic rationale for why signal might persist

Avoid promotional claims from data vendors. Demand empirical evidence with proper validation.

## Decide what a better forecast is worth

Set the benchmark and time-ordered evaluation before tuning. Record the features, models and parameter combinations you try. If you report the winner of a strategy search, explain the search behind that result and check how often its ranking changes across partitions. Keep that diagnosis distinct from the evaluation of a forward trading rule.

Report forecast performance and portfolio performance side by side. Use the same dates and investable universe for the new model and the simple rule. Compare turnover and gross returns first, then apply the same trading-cost assumptions to both portfolios. Which result would reverse if the assumed cost increased? Keep a record of the models tried, so a reader can judge the effect of selecting the winner. [Backtesting lab](https://financialdatascience.co.uk/labs/lab10_backtesting.html) · [Curriculum projects](../CURRICULUM.md#phase-4-advanced-applications-months-1012)

Interpret the result in terms of the financial question. State when each predictor was available and why it could matter. Explain which patterns you can document and which economic mechanisms would need a different research design to test. [Essential readings](../papers/essential-readings.md)

## Implementation Projects

Choose one project from the curriculum. Bring the first deliverable for that route together with the calculation that checks it before estimating a model on more data. The project variants below give you ways to extend that first study. [Curriculum projects](../CURRICULUM.md#phase-4-advanced-applications-months-1012)

### Systematic equity strategy

Can the signal beat your benchmark after costs? Start with a one-period cost table. In this synthetic example, the signal portfolio and the benchmark earn 25 and 18 basis points gross over the same period. Their traded notionals, counting purchases and sales, are 50% and 10% of opening portfolio value. Charge both portfolios 10 basis points per pound traded. Which finishes ahead? Double only the cost rate and see whether the ranking changes.

<details>
<summary>Worked check</summary>

At 10 basis points per pound traded, deduct 5 and 1 basis points of opening portfolio value. Net returns are 20 and 17 basis points. At a 20-basis-point cost rate, net returns are 15 and 16 basis points. The ranking changes because the signal portfolio trades more. The gross advantage of 7 basis points is exactly offset at a cost rate of 17.5 basis points.

</details>

For your first deliverable, produce the same table for one rebalancing period using a signal and a benchmark you can construct with the data available at that date. Record the investable universe, weights, gross returns, traded notional and cost assumptions. Use a simple benchmark such as an equal-weighted portfolio of the same stocks on the same dates. Fix the evaluation period before comparing variants. [Factor lab](https://financialdatascience.co.uk/labs/lab09_factor_replication.html) · [Backtesting lab](https://financialdatascience.co.uk/labs/lab10_backtesting.html)

### Microstructure study

What changes when you measure execution cost against a later quote? Reproduce the matched buy and sell in Task 7 first. Keep the original quote and horizon quote timestamps beside each trade. Check that the realised spread plus the signed midpoint movement equals the effective spread. [Spread exercise](market-microstructure.md#exercise-1-measuring-transaction-costs)

For your first deliverable, show one matched trade per side and state the matching rule, window and units. If you have a suitable sample, specify a question such as whether effective spreads differ at two times of day. Check how many trades match in each period and state how you will account for dependence among trades when quantifying uncertainty. If you use synthetic data, describe what the matching and decomposition demonstrate under your assumptions.

### Reproducible research pipeline

Could another student trace the reported return back to the original prices? Start with the three closes from the quick start and run the portfolio return tests. In a small script or notebook, read those closes from a simple input table, call the return functions and write a two-row table of period returns and ending wealth. Check that the first period earns 5%, the second earns 0% and the final value is £105 under the stated rebalancing and cost assumptions. [Input prices](../QUICKSTART.md#check-one-calculation-by-hand) · [Run the tests](programming-practices.md#running-tests) · [Return functions](../implementations/portfolio_returns.py)

For your first deliverable, give another student the input, the command to regenerate the table and the expected result. Ask them to rerun it from a clean checkout. Once they can trace the figures to the prices and weights, extend the same steps to a small historical sample and document the source, dates and adjustments. [Research pipeline exercise](programming-practices.md#exercise-2-implement-research-pipeline)

### Project 1: Multi-Factor Portfolio with ML Enhancement

Extend the systematic equity strategy by comparing a traditional factor rule with a machine-learning version on the same evaluation dates. Keep the first rule as your benchmark.

**Components**:
- Collect equity characteristics (value, momentum, quality, size, volatility)
- Construct factor portfolios using traditional approaches
- Apply machine learning to predict returns from characteristics
- Implement proper cross-validation with purging and embargo
- Combine predictions with traditional factors
- Optimize portfolio with transaction cost awareness
- Conduct rigorous backtest with realistic assumptions

**Validation**:
- Out-of-sample performance vs. benchmarks
- Turnover and transaction cost analysis
- Factor exposure analysis
- Sensitivity to hyperparameters
- Performance across time periods

### Project 2: Alternative Data Integration

Extend the systematic equity strategy or the reproducible pipeline with one dated alternative-data input. Document when each observation could first have entered the decision.

**Steps**:
- Identify alternative data source (sentiment, web traffic, satellite, etc.)
- Validate data quality and availability dates
- Engineer features from raw data
- Test predictive power out-of-sample
- Evaluate economic significance after transaction costs
- Compare to traditional data sources
- Assess cost-benefit tradeoff

**Considerations**:
- Legal and ethical data usage
- Data preprocessing and cleaning
- Signal decay and adaptation
- Combination with traditional signals

### Project 3: Reinforcement Learning for Execution

Extend the microstructure study to a comparison of execution policies once you can explain how your simulator produces trades and fills.

**Components**:
- Define state space (inventory, spread, volatility, time remaining)
- Define action space (order sizes and types)
- Specify reward function (implementation shortfall, risk-adjusted cost)
- Implement Q-learning or policy gradient method
- Fit or calibrate the environment on a training period, then hold its parameters fixed for evaluation.
- Specify how the simulator handles queue position, latency, partial fills and market impact. A historical replay records orders and fills that occurred. It cannot tell you which orders a different policy would have filled or how other traders would have responded. If the simulator assumes orders are too small to affect the book, say where that assumption is plausible.
- Evaluate the learned policy, an even execution schedule and an Almgren–Chriss schedule on the same held-out scenarios. Give all three the same parent order, deadline and treatment of unfinished quantity. Change one fill or impact assumption and see whether the ranking survives.

**Validation**:
- Out-of-sample execution cost vs. benchmarks
- Robustness to market conditions
- Interpretability of learned policy
- Computational requirements for real-time use

## Assessment Criteria

You have adequate preparation in advanced topics when you can:

1. **Apply ML to finance correctly**: Implement proper cross-validation for time series. Avoid lookahead bias. Account for transaction costs in model evaluation.

2. **Evaluate factor strategies critically**: Distinguish robust factors from data mining. Understand economic rationale. Implement with attention to transaction costs and capacity.

3. **Work with alternative data**: Evaluate data quality. Engineer features appropriately. Assess economic value relative to cost.

4. **Integrate multiple methods**: Combine econometric, machine learning, and microstructure methods coherently. Understand when each approach adds value.

5. **Maintain critical perspective**: Question published results. Test robustness. Identify limitations. Distinguish marketing from rigorous research.

6. **Build production-quality implementations**: Create reproducible, tested, documented research pipelines suitable for live trading or institutional research.

If you can accomplish these tasks, you have capability for advanced quantitative research and strategy development. Continue learning from research papers, attending conferences, and implementing new methods as field evolves.

## Research Frontiers

Current active research areas (evaluate critically—not all will prove valuable):

**Causal machine learning**: Combining causal inference from econometrics with prediction from machine learning. Promising for strategy development where causal understanding matters.

**Deep learning for time series**: Attention mechanisms, transformers, and other architectures. Mixed evidence in finance—sometimes helps, often doesn't justify complexity.

**Reinforcement learning**: Applications to trading, execution, and portfolio construction. Theoretically appealing, practically challenging due to sample efficiency and stability issues.

**Explainable AI**: Making black-box models interpretable. Valuable for understanding what drives model predictions and identifying when models may fail.

**ESG integration**: Incorporating environmental, social, and governance factors. Active research on whether ESG predicts returns or represents separate investor preferences.

**Cryptocurrency and DeFi**: Unique features (continuous trading, on-chain data, MEV) create new opportunities and challenges. Market maturity still developing.

Approach research frontiers with skepticism. Most "innovations" prove incremental or fail under scrutiny. Focus on methods with solid theoretical foundations and robust empirical validation.

## Further Reading

For continued development:

**Academic journals**: JF, JFE, RFS, JFQA for top-tier research. QF, JPM for practitioner-oriented work.

**Working papers**: SSRN, arXiv for recent research before publication. Variable quality—evaluate critically.

**Conferences**: AFA, WFA, FMA for academic research. CQA, QuantCon for practitioner focus.

**Industry publications**: AQR, Research Affiliates, and other systematic managers publish quality research.

Continuous learning essential. Quantitative finance evolves as markets change, data becomes available, and methods develop. Foundations here enable adaptation and continued growth.

---

*This resource reflects teaching experience at Ulster University Business School's Centre for Finance and Responsible Technology.*

