# Market Microstructure and Trading

A backtest may price every purchase at the midpoint between the bid and ask. An order that needs to trade immediately may pay the ask, and an order larger than the available quantity may trade at several prices. Market microstructure links those differences to the way orders become trades. Read the theory alongside trades, quotes and an execution problem. [Market microstructure in the curriculum](../CURRICULUM.md#phase-3-market-microstructure-months-79)

## Preparation

Start with a trade and its accompanying quote. Make sure you can work with time stamps and explain what a spread measures. Review information and prices, time-series methods and probability as you move into models of dealer behaviour and optimal execution.

## Core Resources

### Market Microstructure Theory (Maureen O'Hara)

Why might a dealer quote different prices to buy and to sell? Read Chapters 2 and 3 side by side. The inventory models give the dealer a reason to adjust quotes as the position changes. The information-based models ask what an incoming order might reveal about value. Write down a prediction from each model and say what data you would need to tell them apart. Chapter 1 introduces the market-making problem if you are new to it. [Wiley contents](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/accounting-13ac/corporate-finance-13ac3/market-microstructure-theory-978-1-55786-443-7)

For strategic trading, use Chapters 4 and 5 for the models of informed and uninformed traders. Chapter 6 follows the implications for prices. Read Chapter 8 if your question concerns liquidity across markets.

### Empirical Market Microstructure (Joel Hasbrouck)

What can you measure with trades alone, and what requires quotes? For Task 7, start with Chapter 14 on the measurement of trading costs. Chapter 3 gives you the Roll model if you want to estimate spreads from trade prices. Compare that estimate with a measure from matched trades and quotes and state what assumptions the comparison depends on. Use Chapters 12 and 13 when your question requires limit order markets and depth. [Oxford contents](https://academic.oup.com/book/52241) · [Spread exercise](#exercise-1-measuring-transaction-costs)

Use Chapter 9 to move from a single trade to dynamic models of prices and order flow. Chapter 10 covers multiple securities and prices. For venue-level price discovery, read the paper on information shares alongside the book. [Price discovery readings](../papers/essential-readings.md#22-information-content-and-price-discovery)

### Algorithmic and High-Frequency Trading (Álvaro Cartea, Sebastian Jaimungal & José Penalva)

How quickly should you execute a large order? Start with Sections 6.2–6.5 for continuous execution with temporary and permanent impact, then compare your schedule with an even schedule in Task 8. Chapter 7 extends the problem to order flow and dark pools. Chapter 8 lets you compare limit and market orders, and Chapter 9 studies volume targets. [Cambridge contents](https://assets.cambridge.org/97811070/91146/frontmatter/9781107091146_frontmatter.pdf) · [Execution exercise](#exercise-2-optimal-execution-implementation)

For Task 9, use Section 4.3 to follow how prices and depth change in the order book. Read Chapter 10 when you are ready to explain the effect of inventory and adverse selection on a market maker's quotes. Chapter 5 develops the optimal control methods used in these models. [Order book exercise](#exercise-3-limit-order-book-simulation)

## Supplementary Resources

### Trading and Exchanges: Market Microstructure for Practitioners (Larry Harris)

Use Chapters 4 and 6 to decide how an order changes the book and when it can execute. Write down what happens if the best quote has less depth than your order needs. Use Chapter 21 to relate the resulting execution prices to a measure of trading costs. [Oxford contents](https://academic.oup.com/book/52292)

### The Microstructure Approach to Exchange Rates (Richard K. Lyons)

Why might dealer trades help explain movements in exchange rates? Read Chapters 2 and 3 for order-flow information and the institutional setting. Use Chapter 5 to consider what you could measure with trades from one dealer or venue. State whose orders your data cover and what that limits you to saying about price discovery. [MIT Press contents](https://doi.org/10.7551/mitpress/4602.001.0001)

### High-Frequency Trading: A Practical Guide to Algorithmic Strategies and Trading Systems (Irene Aldridge)

Use Chapters 3–5 of the second edition to connect orders and limit order books to the data you need for a cost estimate. For one proposed measure, list which inputs come from the feed and which you would have to infer. [Wiley contents](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/finance-investments-13fi/trading-13fi4/high-frequency-trading-978-1-118-34350-0)

### Empirical Asset Pricing: The Cross Section of Stock Returns (Turan Bali, Robert Engle & Scott Murray)

Use Chapter 13 if your question is whether liquidity helps explain differences in returns across stocks. Start in Section 13.1 with the measurement choices and follow one measure into the portfolio sorts or regressions in Section 13.5. Explain how the unit and time horizon of the measure differ from a spread estimated trade by trade. [Wiley contents](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/empirical-asset-pricing-978-1-118-09504-1)

## Foreign Exchange Microstructure: Specific Considerations

FX markets present distinctive microstructure features:

**Decentralised OTC market**: No central limit order book. Trading occurs bilaterally between dealers or via electronic platforms (EBS, Reuters). This affects price discovery and liquidity measurement.

**Dealer networks**: Interdealer trading creates layered market structure. Order flow information propagates through dealer networks. This generates correlation patterns in currencies and "hot potato" trading dynamics.

**Institutional structure**: Market operates 24 hours across time zones. Different trading venues and platforms fragment liquidity. Electronic trading increasingly dominant but voice broking persists for large orders.

**Customer order flow.** The orders you observe may come from firms hedging, asset managers rebalancing or traders taking new positions. Record the customers and venues your sample covers. If signed volume predicts returns over your horizon, consider what the design can tell you about price pressure and information.

**Carry trade dynamics**: Popular strategy of borrowing low-yield currencies and investing in high-yield currencies creates systematic flow patterns and correlation structure.

For students focusing on FX:

1. **Study Lyons carefully**: His framework remains relevant despite technological changes
2. **Understand order flow analysis**: Examine how order flow predicts returns short-term
3. **Learn institutional details**: FX market conventions differ from equities (price quotes, settlement, trading hours)
4. **Recognise multi-venue complexity**: Liquidity fragmentation across platforms complicates execution
5. **Account for triangular arbitrage**: Cross-rate relationships constrain prices across currency pairs

## Check the execution assumptions

Start with the execution price $p$, the quote midpoint just before execution $m_0$, and the midpoint $m_h$ at a stated horizon after the trade. Prices are in pounds per share. Use a trade sign $q$ of +1 for a buyer-initiated trade and −1 for a seller-initiated trade. Use the two-sided scale for each spread measure.

- **Quoted spread** is the pre-trade ask less the pre-trade bid.
- **Effective spread** is $2q(p-m_0)$. It measures the execution price against the initial midpoint.
- **Realised spread** is $2q(p-m_h)$. It measures the execution price against the later midpoint.
- **Signed midpoint movement**, often called the price-impact component, is $2q(m_h-m_0)$. The realised spread and this component add up to the effective spread. This decomposition alone does not establish how much the trade caused the midpoint to move.

**Illustration.** Consider a synthetic buy at £100.02 when the bid is £99.98 and the ask is £100.02. Five minutes later the midpoint is £100.01. The quoted spread is £0.04 per share and the effective spread is twice £0.02, also £0.04. The realised spread is twice £0.01, or £0.02. The midpoint rose by £0.01, giving a £0.02 midpoint component on the same scale. Work through the sell in the exercise and see what happens when the midpoint rises after a sale. [Transaction cost exercise](#exercise-1-measuring-transaction-costs)

For execution, use the spread, available depth and any actual fills to decide how to model the price and quantity a strategy could have traded. Show how results change when you vary order size, delay or the treatment of partially filled orders.

For a liquidity-providing strategy, examine both fill rates and subsequent price movements. An order can be more likely to fill just before the price moves against it. State how the simulator models that selection and show how sensitive the result is to the assumption.

Compare spreads and volume across the trading day before applying a single cost estimate to every trade. For volatility estimated from transactions, check how the sampling interval changes the result. Bid–ask bounce and asynchronous trading can matter at fine intervals. Document market or rule changes that limit comparisons across periods.

## Practical Implementation Considerations

### Data Requirements and Processing

Choose the data for the measure. For spreads you need time-stamped trades and quotes, and a trade direction supplied by the feed or inferred using a documented rule. To reconstruct depth or study cancellations, check whether the feed records those book events at usable resolution. Check the coverage and permissions before committing to an exercise. Potential sources include:

- NYSE TAQ (Trades and Quotes)
- Thomson Reuters Tick History
- Lobster (full order book reconstruction)
- Exchange-specific data feeds

**Data cleaning**: Essential preprocessing steps:

- Remove bad ticks (prices outside reasonable bounds)
- Handle stock splits and dividends
- Classify trade direction (Lee-Ready algorithm or exchange flags)
- Synchronise multiple data feeds
- Handle missing data and exchange outages

**Storage and processing**: High-frequency data is large. Efficient storage (HDF5, Parquet) and processing (pandas, Dask, Arctic) prove essential. Working with raw tick data requires significant computational resources.

### Transaction Cost Modelling

**Components of transaction costs**:

1. **Bid-ask spread**: Immediate cost of demanding liquidity
2. **Market impact**: Price moves against you as you trade
3. **Timing cost**: Price moves before you complete execution
4. **Opportunity cost**: Missed trades due to limit orders not filling

**Estimation approaches**:

- **Empirical measurement**: Use actual execution data to estimate costs as function of trade size, volatility, and market conditions
- **Trade and quote measures** use the initial midpoint for effective spread and a fixed later midpoint for realised spread. Calculate both with the side and scale used in the [worked example](#check-the-execution-assumptions).
- **Implementation shortfall**: Compare execution price to decision price
- **Price impact models**: Estimate temporary and permanent impact components

Show how the result changes over plausible costs for the size and liquidity of your trades. Report the cost at which the strategy's apparent advantage disappears if it falls inside that range.

### Execution Algorithms

**Basic strategies**:

- **TWAP (Time-Weighted Average Price)**: Trade evenly over time
- **VWAP (Volume-Weighted Average Price)**: Trade proportional to volume
- **POV (Percent of Volume)**: Target fraction of market volume

**Optimal execution**:

- **Almgren-Chriss**: Balance market impact vs. timing risk
- **Adaptive algorithms**: Adjust to realised market conditions
- **Dark pool strategies**: Access hidden liquidity

**Implementation considerations**:

- Child order sizing (avoid being too large fraction of volume)
- Timing of orders (avoid predictable patterns)
- Order type selection (limit vs. market, hidden vs. displayed)
- Multi-venue routing (smart order routing across exchanges)

### Risk Management for Trading Systems

**Pre-trade risk controls**:

- Position limits (gross and net exposure)
- Order size limits (prevent fat finger errors)
- Price bounds (reject orders far from market)
- Throttling (prevent excessive order rates)

**Intraday monitoring**:

- Profit and loss tracking
- Position reconciliation
- Fill rate monitoring
- Adverse selection detection

**Circuit breakers and kill switches**:

- Automatic shutdown on large losses
- Manual kill switches for emergency
- Exchange connectivity monitoring
- Data feed quality checks

**Post-trade analysis**:

- Transaction cost analysis (TCA)
- Fill rate analysis
- Adverse selection measurement
- Strategy performance attribution

## Implementation Exercises

### Exercise 1: Measuring Transaction Costs

Does the same move in the quote midpoint have the same effect on realised spread for a buy and a sell? Begin with these synthetic records for one security on one day. All times use the same clock and all prices are in pounds per share. The trade side is supplied.

| Trade time | Side | Execution price |
|---|---|---:|
| 10:00:00 | Buy | 100.02 |
| 10:10:00 | Sell | 99.98 |

| Quote time | Bid | Ask |
|---|---:|---:|
| 09:59:59 | 99.98 | 100.02 |
| 10:05:00 | 99.99 | 100.03 |
| 10:09:59 | 99.98 | 100.02 |
| 10:15:00 | 99.99 | 100.03 |

For each trade, take the last quote strictly before the trade as the initial quote. Take the last quote at or before five minutes after the trade as the horizon quote. Each horizon in this example has an exact quote. Keep the two quote timestamps in your output so you can check the matches. Report the quoted, effective and realised spreads and the signed midpoint movement. Check the decomposition for both trades before aggregating.

<details>
<summary>Worked check</summary>

| Side | Quoted spread | Effective spread | Realised spread | Signed midpoint movement |
|---|---:|---:|---:|---:|
| Buy | £0.04 | £0.04 | £0.02 | £0.02 |
| Sell | £0.04 | £0.04 | £0.06 | −£0.02 |

The sell executes two pence below the initial midpoint and three pence below the later midpoint. Multiplying those price differences by −2 gives the effective and realised spreads. Now keep the execution fixed and change only the final quote to £99.97 bid and £100.01 ask. Predict the realised spread before recalculating it. It falls to £0.02 because the midpoint movement changes sign.

</details>

When you move to an empirical sample, check access to trades and quotes, such as NYSE TAQ. Set rules for same-time records, stale or missing matches and trade direction before calculating spreads. If the feed lacks trade direction, document how you infer it and check how sensitive your results are to that rule. Then compare spreads across trade sizes or times of day and report how many trades you could match.

### Exercise 2: Optimal Execution Implementation

How much sooner should you trade when you are concerned about prices moving during execution? Begin with four equal intervals and a parent order to sell 1,000 shares. In this synthetic benchmark, assume zero drift and model costs with only temporary impact. With the same positive cost coefficient in each interval and zero timing-risk penalty, the objective is proportional to the sum of squared shares traded. Compare an even schedule with sales of 400, 300, 200 and 100 shares. Which has the smaller sum? Then introduce a positive timing-risk penalty and compare the two schedules under the same impact assumptions.

<details>
<summary>Worked check</summary>

The even schedule sells 250 shares per interval and gives a sum of 250,000 shares squared. The front-loaded alternative gives 300,000 shares squared. To convert either sum to pounds, multiply by the common impact coefficient in pounds per share squared. With equal coefficients and a fixed total quantity, the even schedule minimises the sum because any difference between one interval's quantity and 250 shares adds squared deviations to the objective.

</details>

Use the outline below to specify an Almgren–Chriss model before implementing it. [Almgren and Chriss (2001)](https://doi.org/10.21314/JOR.2001.041)

```python
def almgren_chriss_execution(X, T, n_intervals, sigma, eta, gamma, risk_aversion):
    """
    Compute optimal execution schedule following Almgren-Chriss.
    
    Parameters:
    X: Total shares to execute
    T: Total time in the time unit used to calibrate the model
    n_intervals: Number of equal execution intervals
    sigma: Price volatility in pounds per share per square root of the time unit
    eta: Temporary impact parameter
    gamma: Permanent impact parameter
    risk_aversion: Penalty weight on the variance of execution cost
    
    Returns:
    schedule: Shares executed in each interval
    expected_cost: Expected execution cost in pounds
    expected_variance: Variance of execution cost in pounds squared
    """
    # Your implementation here
    pass
```

Tasks:

- Implement the Almgren-Chriss model from first principles
- Estimate parameters (sigma, eta, gamma) from historical data
- Compare optimal trajectory to TWAP benchmark
- Simulate executions and measure realised costs
- Investigate sensitivity to risk aversion parameter
- Extend to incorporate stochastic volatility

### Exercise 3: Limit Order Book Simulation

Build a small order book before adding a market-making rule. In a synthetic book, suppose there are 30 shares offered at £100.02 and 50 shares at £100.03. Send a market buy for 50 shares and check that it fills 30 shares at the first price and 20 at the second. The average fill is £100.024, and 30 shares remain at the second price. Change only the size of the first queue to 10 shares and predict the average fill price. Keep price priority, timestamps and the fill rule explicit when you add orders at the same price.

<details>
<summary>Check the changed queue</summary>

The order fills 10 shares at £100.02 and 40 at £100.03. Its average fill price is £100.028 and 10 shares remain at £100.03. With fewer shares available at the best ask, more of the order has to trade at the higher price.

</details>

Use the starter class to represent those events.

```python
class LimitOrderBook:
    """
    Simulated limit order book for market making research.
    """
    
    def __init__(self, tick_size, initial_mid):
        """
        Initialize order book.
        
        Parameters:
        tick_size: Minimum price increment
        initial_mid: Initial midpoint price
        """
        # Your implementation here
        pass
    
    def submit_limit_order(self, side, price, size):
        """Submit limit order to book."""
        pass
    
    def submit_market_order(self, side, size):
        """Submit market order, walk the book."""
        pass
    
    def cancel_order(self, order_id):
        """Cancel outstanding limit order."""
        pass
    
    def simulate_external_flow(self, intensity, informed_fraction):
        """Simulate arrival of external orders."""
        pass
```

Tasks:

- Implement order book with realistic matching logic
- Model external order flow using Poisson processes
- Include informed traders with higher cancellation rates
- Test simple market making strategies
- Measure adverse selection costs
- Investigate inventory risk management approaches
- Analyse profitability under different market conditions

### Exercise 4: High-Frequency Volatility Estimation

Implement realised volatility measures accounting for microstructure noise:

```python
def realised_measures(prices, timestamps, method='5min', noise_robust=True):
    """
    Compute realised volatility accounting for microstructure noise.
    
    Parameters:
    prices: High-frequency price series
    timestamps: Corresponding timestamps
    method: '5min' (sample at 5-minute intervals), 'kernel', 'preaveraging'
    noise_robust: Whether to apply noise-robust corrections
    
    Returns:
    realised_volatility: Square root of the session variance, in decimal return units
    realised_variance: Session variance in squared decimal return units
    """
    # Your implementation here
    pass
```

Tasks:

- Download tick-by-tick data for liquid equity
- Implement sparse sampling (5-minute returns)
- Implement realised kernel estimator
- Implement pre-averaging estimator
- Compare estimates across methods
- Investigate signature plots (variance vs. sampling frequency)
- Compare realised variance with a GARCH variance forecast for the same horizon. Explain what each measure uses and where price noise could change the comparison.

### Exercise 5: Order Flow Analysis

Analyse information content of order flow:

```python
def order_flow_analysis(trades, returns, windows=[5, 10, 30]):
    """
    Analyse predictive content of signed order flow.
    
    Parameters:
    trades: DataFrame with trade prices, sizes, directions
    returns: Corresponding return series
    windows: Forecast horizons to test (in minutes)
    
    Returns:
    regression_results: Order flow impact on returns at different horizons
    information_content: Fraction of variance explained
    duration_analysis: Analysis of time between trades
    """
    # Your implementation here
    pass
```

Tasks:

- Compute signed order flow (buy-initiated minus sell-initiated volume)
- Regress future returns on order flow at various horizons
- Test whether order flow predicts returns (informativeness)
- Decompose price changes into permanent and transitory components
- Investigate differences between institutional and retail order flow
- Compare information content across securities

## Assessment Criteria

You have adequate microstructure knowledge when you can:

1. **Explain market functioning**: Describe how different market structures (dealer, order-driven, hybrid) operate. Explain role of liquidity providers and price discovery mechanisms.

2. **Measure transaction costs**: Implement spread measures, price impact estimation, and transaction cost analysis. Understand what each measure captures and limitations.

3. **Model optimal execution**: Understand tradeoff between market impact and timing risk. Implement optimal execution algorithms and compare to naïve benchmarks.

4. **Recognise adverse selection**: Identify situations where informed trading occurs. Measure order flow toxicity and design strategies avoiding adverse selection.

5. **Handle high-frequency data**: Clean and process tick data appropriately. Implement estimators accounting for microstructure noise.

6. **Evaluate trading strategies realistically**: Incorporate realistic transaction costs, market impact, and execution constraints in backtests. Distinguish viable strategies from spurious backtests.

If you can accomplish these tasks, microstructure knowledge is adequate for realistic strategy implementation. If not, identify specific gaps and address them.

---

*This resource reflects teaching experience and industry collaboration at Ulster University Business School's Centre for Finance and Responsible Technology.*
