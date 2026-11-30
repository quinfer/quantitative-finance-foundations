# Implementation Practice and Software Engineering

A notebook can produce a plausible return series even when the input dates are reversed. A small test with a known answer can catch that error. Version control and a record of the inputs then let you explain how a result changed. Start with the data and checks for one calculation, and organise the analysis so someone else can rerun it. [Quick Start](../QUICKSTART.md)

## Preparation

Run the quick-start example on its three closes. Next put those prices in a dated table and get the same £105.00 result from pandas. Use the £105.00 result to check your function. Then reverse the dates and decide whether your version should sort the table or refuse it. [Quick-start calculation](../QUICKSTART.md#check-one-calculation-by-hand) · [First test](#run-your-first-test)

## Core Resources

### Python for Data Analysis (Wes McKinney)

Use the third edition alongside one dated price file. Select the sections you need for the calculation you are doing. [Author’s open third edition](https://wesmckinney.com/book/)

- **Chapters 2–5.** Choose the refreshers on Python, arrays and pandas you need to inspect three prices and compute two returns.
- **Chapters 6–8.** Load the prices, check missing values and join a second file. Write down the columns that identify a unique observation. With fundamentals, check the dates on which the values became available.
- **Chapters 9–11.** Plot the return series, group a panel by security and apply the rolling window. Check one group and one window by hand before applying the operation to the panel.
- **Chapter 12.** Consult the modelling libraries when the data and evaluation split are ready to use.

### Effective Python (Brett Slatkin)

Use the third edition when you turn several notebook cells into a function. Start with Chapter 3 on loops and iterators. Try its paired iteration ideas on consecutive closes. What happens when you give the function a closing price for one asset and omit the other? Use Chapter 5 on functions to decide how to report that input error. If you revisit the design later, use Chapter 7 to consider whether a small function or a class gives the caller a clearer interface. [Author’s third-edition contents](https://effectivepython.com/)

### Python for Finance (Yves Hilpisch)

Use the second edition after your first portfolio check.

- **Chapters 4, 5 and 7.** Use NumPy and pandas to organise prices, then plot the resulting series. Keep the dates on the plot so you can trace a change to the input.
- **Chapters 8 and 9.** Read the time series and input/output sections when loading a price file. Reproduce one rolling statistic by hand before running it on the whole sample.
- **Chapters 11–13.** Consult the mathematical tools for optimisation, the simulation examples and the portfolio optimisation section when you extend your risk calculation.
- **Chapters 17–21.** Follow the valuation, simulation and calibration material for a derivatives project. Begin by pricing one contract under assumptions you can state.

[Publisher’s second-edition contents and time series preview](https://www.oreilly.com/library/view/python-for-finance/9781492024323/ch08.html)

## Supplementary Resources

### Clean Code (Robert C. Martin)

In the first edition, start with Chapters 2 and 3 on names and functions. Try the ideas on a short return calculation. Can a reader tell from the name or signature whether the input is a price, a simple return or a wealth index? Read Chapter 7 when deciding how to handle a missing value, or Chapter 9 when revising the tests. The examples use Java, so carry the design question over to your Python code. [Publisher’s first-edition contents](https://www.informit.com/store/clean-code-a-handbook-of-agile-software-craftsmanship-9780132350884)

### Test-Driven Development with Python (Harry Percival)

Read Chapters 2–4 of the third edition alongside the first test below. The book works through a web application. Follow how the author uses Python’s `unittest` and how a failed test guides the next edit. Transfer that sequence to the £105 portfolio calculation with an expected output you can check before writing the function. [Author’s open third edition](https://www.obeythetestinggoat.com/pages/book.html) · [First test](#run-your-first-test)

### Fluent Python (Luciano Ramalho)

Use the second edition when a specific design question comes up. Chapter 7 shows how to pass functions as arguments. Try this when comparing two trading rules through the same evaluation function. Chapter 13 covers interfaces and protocols and Chapter 17 covers iterators and generators. Consult those chapters when you need simulations to share an interface or your data to arrive one observation at a time. [Publisher’s second-edition contents](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/)

### Python Packages (Tomas Beuzen & Tiffany Timbers)

When someone needs to install your code, use Chapters 3 and 4 to organise a package, then Chapter 5 to set up a test they can run. Chapter 6 covers documentation, Chapter 7 releasing and versioning, and Chapter 8 continuous integration and deployment. Start with the command a new user should be able to run and the result it should produce. [Authors’ open book](https://py-pkgs.org/)

## Version Control with Git

Version control proves essential for:

- Tracking changes and understanding code evolution
- Collaborating with others without conflicts
- Experimenting without fear of breaking working code
- Recovering from mistakes
- Documenting what changed and why

### Essential Git Commands

**Initial setup**:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

**Creating and cloning repositories**:

```bash
git init  # Initialize new repository
git clone <url>  # Clone existing repository
```

**Basic workflow**:

```bash
git status  # Check what has changed
git add <file>  # Stage changes for commit
git commit -m "Descriptive message"  # Commit changes
git push  # Push commits to remote
git pull  # Pull changes from remote
```

**Branching**:

```bash
git branch feature-name  # Create branch
git checkout feature-name  # Switch to branch
git checkout -b feature-name  # Create and switch
git merge feature-name  # Merge branch into current
```

**Viewing history**:

```bash
git log  # View commit history
git diff  # View unstaged changes
git diff --staged  # View staged changes
```

### Git Best Practices for Research

**Commit frequently**: Make small, focused commits rather than large changes. Each commit should represent one logical change.

**Write meaningful commit messages**: First line should be concise summary (<50 characters). Optionally include detailed explanation of what changed and why.

**Use branches for experiments**: Create feature branches for new models, strategies, or analyses. Keep main branch stable.

**Don't commit generated files**: Use `.gitignore` to exclude output files, figures, and cached data. Only commit source code and small reference datasets.

**Tag releases**: Use tags to mark specific versions (paper submission, thesis chapter completion, production release).

**Example workflow**:

```bash
# Starting new feature
git checkout -b backtest-transaction-costs

# Make changes, test, iterate
git add trading/costs.py tests/test_costs.py
git commit -m "Implement price impact model from Almgren-Chriss"

# Continue development
git add backtesting/engine.py
git commit -m "Integrate transaction costs into backtest"

# Ready to merge
git checkout main
git merge backtest-transaction-costs
git tag v1.2.0-transaction-costs
```

## Testing Quantitative Finance Code

Which error would your test catch? Start with returns and wealth from a calculation you can reproduce by hand. Then check what happens when you connect that calculation to a portfolio or backtest.

### Run your first test

From the repository root, run the tests with Python's standard library.

```bash
python3 -m unittest discover -s tests -v
```

The first example checks the two returns and £105.00 ending wealth from the quick start. The other cases check that +5% and −5% compound to a loss and that an incomplete set of prices raises an error. Read the `assertAlmostEqual` lines. Which test would catch code that treated +5% and −5% as cancelling each other? [Test code](../tests/test_portfolio_returns.py) · [Return and wealth functions](../implementations/portfolio_returns.py) · [Quick-start Python check](../QUICKSTART.md#check-it-in-python)

The following templates show how to test your own implementations. Their input files and application functions come from the project you build. The first tests above run directly from this repository.

### Unit Tests

Use annual expected returns and annual covariances of synthetic decimal returns. These tests assume an optimiser that returns fully invested, long-only weights and treats the target return as an equality. With two assets returning 10% and 12%, a target of 11% requires equal weights.

In the three-asset case, the minimum-variance weights are 60%, 20% and 20%. They give an expected return of 9.2% and volatility of about 17.32% per year. The only long-only solution at an 8% target has 20% volatility. Check the minimum first and then test whether volatility rises as you move up the efficient branch.

```python
import numpy as np
from portfolio import markowitz_optimization


def test_markowitz_portfolio_simple():
    """Compare the weights with the two-asset hand calculation."""
    mu = np.array([0.10, 0.12])
    Sigma = np.array([[0.04, 0.01],
                      [0.01, 0.09]])
    weights = markowitz_optimization(mu, Sigma, target_return=0.11)
    np.testing.assert_allclose(weights, [0.5, 0.5], rtol=0, atol=1e-6)


def test_markowitz_portfolio_efficient_frontier():
    """Check the minimum and the efficient branch above it."""
    mu = np.array([0.08, 0.12, 0.10])
    Sigma = np.array([[0.04, 0.01, 0.02],
                      [0.01, 0.09, 0.03],
                      [0.02, 0.03, 0.06]])

    expected_minimum = np.array([0.6, 0.2, 0.2])
    minimum_return = expected_minimum @ mu
    targets = np.linspace(minimum_return, mu.max(), 10)
    volatilities = []

    for target in targets:
        weights = markowitz_optimization(mu, Sigma, target_return=target)
        assert np.isclose(weights.sum(), 1, rtol=0, atol=1e-6)
        assert np.all(weights >= -1e-6)
        assert np.isclose(weights @ mu, target, rtol=0, atol=1e-6)
        volatilities.append(np.sqrt(weights @ Sigma @ weights))

    expected_volatility = np.sqrt(expected_minimum @ Sigma @ expected_minimum)
    assert np.isclose(volatilities[0], expected_volatility, rtol=0, atol=1e-6)
    assert np.all(np.diff(volatilities) >= -1e-6)
```

### Integration Tests

Check that the backtest's ending wealth in pounds agrees with the decimal net simple returns after costs. With no external cash flows, each return applies to the wealth at the start of that period. For example, £100,000 × 1.05 × 0.95 is **£99,750**. Use a case with trading costs and check one fee separately. Agreement between returns and wealth can also occur when the backtest omits a fee from both series.

```python
from math import isclose

from implementations.portfolio_returns import compound_wealth


def test_backtest_pipeline():
    """Check that net returns and wealth agree for the same periods."""
    prices = load_test_data("sample_prices.csv")
    signals = momentum_strategy(prices, lookback=20)
    trades = signal_to_trades(signals, position_limit=0.1)
    initial_wealth = 100_000
    results = run_backtest(prices, trades, initial_capital=initial_wealth,
                           transaction_cost=0.001)

    net_returns = results["returns"]
    end_of_period_wealth = results["equity_curve"].loc[net_returns.index]
    assert not net_returns.empty and net_returns.notna().all()
    expected_wealth = compound_wealth(initial_wealth, net_returns)
    assert isclose(end_of_period_wealth.iloc[-1], expected_wealth,
                   rel_tol=0, abs_tol=0.01)
```

### Property-Based Tests

Use [Hypothesis](https://hypothesis.readthedocs.io/) to generate synthetic daily returns for the [Sharpe ratio function](#docstrings) below. Expressing returns and the risk-free quote in the same rescaled units leaves the ratio unchanged. When every return is the same, standard deviation is zero and the function returns `nan`. The test checks that case before comparing two finite ratios.

```python
import numpy as np
from hypothesis import given, strategies as st


@given(st.lists(st.integers(min_value=-1000, max_value=3000), min_size=2, max_size=100))
def test_sharpe_ratio_is_invariant_to_positive_scaling(return_basis_points):
    returns = np.asarray(return_basis_points) / 10_000
    sharpe = calculate_sharpe_ratio(returns, risk_free_rate=0.02)
    scaled_sharpe = calculate_sharpe_ratio(2 * returns, risk_free_rate=0.04)

    if np.ptp(returns) == 0:
        assert np.isnan(sharpe) and np.isnan(scaled_sharpe)
        return

    assert np.isfinite(sharpe) and np.isfinite(scaled_sharpe)
    np.testing.assert_allclose(scaled_sharpe, sharpe, rtol=1e-12, atol=1e-12)
```

### Regression Tests

Save a reference only after checking how the estimate was produced. For a GARCH model, record the return scale, likelihood, initial variance and library version. A regression test can flag a change in the calculation when you rerun it under those settings.

```python
def test_garch_estimation_regression():
    """Test GARCH estimation produces consistent results."""
    # Load fixed test data
    returns = load_test_data('spy_returns_2020.csv')
    
    # Estimate GARCH(1,1)
    results = garch_estimation(returns, p=1, q=1)
    
    # Compare to saved reference results
    reference = load_reference('garch11_spy_2020.pkl')
    
    np.testing.assert_allclose(results['parameters'], 
                               reference['parameters'],
                               rtol=1e-4)
    np.testing.assert_allclose(results['conditional_variance'], 
                               reference['conditional_variance'],
                               rtol=1e-4)
```

### Running Tests

Keep the standard-library command above for the repository tests. If you adopt the property-based template in your own project, install `pytest` and `hypothesis` in its environment. Put the test and its Sharpe calculation where your project can import them. Then run `python -m pytest` from that project's root.

## Code Organisation and Project Structure

Well-organised code remains maintainable as complexity grows. Standard structure for quantitative finance projects:

```
project/
├── README.md                 # Project overview and setup instructions
├── requirements.txt          # Python dependencies
├── setup.py                  # Package installation configuration
├── .gitignore               # Files to exclude from version control
│
├── data/                    # Data files (add to .gitignore if large)
│   ├── raw/                 # Original unmodified data
│   ├── processed/           # Cleaned and processed data
│   └── external/            # Data from external sources
│
├── src/                     # Source code
│   ├── __init__.py
│   ├── data/               # Data loading and processing
│   ├── features/           # Feature engineering
│   ├── models/             # Statistical and ML models
│   ├── portfolio/          # Portfolio construction
│   ├── backtesting/        # Backtesting engine
│   └── utils/              # Utility functions
│
├── tests/                   # Test files mirroring src/ structure
│   ├── __init__.py
│   ├── test_data/
│   ├── test_models/
│   ├── test_portfolio/
│   └── test_backtesting/
│
├── notebooks/               # Jupyter notebooks for exploration
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_development.ipynb
│   └── 03_backtest_analysis.ipynb
│
├── scripts/                 # Executable scripts
│   ├── download_data.py
│   ├── run_backtest.py
│   └── generate_report.py
│
├── docs/                    # Documentation
│   ├── methodology.md
│   ├── data_dictionary.md
│   └── api_reference.md
│
└── results/                 # Output files (add to .gitignore)
    ├── figures/
    ├── tables/
    └── reports/
```

### Key Principles

**Separation of concerns**: Data loading, feature engineering, modelling, and evaluation in separate modules. Each module has single, well-defined responsibility.

**Notebooks for exploration, scripts for production**: Use Jupyter notebooks for interactive exploration and visualization. Once analysis is refined, move code to modules and create scripts for automated execution.

**Tests mirror source structure**: Every source module has corresponding test file. Makes tests easy to find and maintain.

**Documentation alongside code**: README explains project and setup. Additional documentation in docs/ directory. Docstrings on all functions and classes.

**Configuration separate from code**: Store parameters, file paths, and settings in configuration files (YAML, JSON, or ConfigParser format) rather than hardcoding.

## Documentation

Good documentation helps collaborators (including future self) understand code:

### Docstrings

When two Sharpe ratios differ, first check the frequency of returns, the risk-free quote and the volatility convention. This function uses a fixed risk-free quote and sample standard deviation. The square-root annualisation treats annual excess return as a sum and assumes that one-period excess returns have a stable mean and variance and are uncorrelated over time. [Sharpe on time aggregation](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm)

```python
import numpy as np


def calculate_sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252):
    """Calculate the annualised Sharpe ratio from periodic returns.

    Parameters
    ----------
    returns : array-like
        One-dimensional series of finite decimal simple returns.
    risk_free_rate : float, optional
        Fixed annual risk-free quote, expressed as a decimal. Divide this
        arithmetic quote by periods_per_year to get the per-period rate.
    periods_per_year : int, optional
        Number of observations per year (252 trading days by default).

    Returns
    -------
    float
        Mean excess return divided by its sample standard deviation and
        multiplied by the square root of periods_per_year. Returns nan
        for fewer than two observations or a constant return series.

    Examples
    --------
    >>> returns = [0.01, 0.02, -0.01, 0.03, 0.00]
    >>> round(calculate_sharpe_ratio(returns), 3)
    10.04

    References
    ----------
    Sharpe, W. F. (1966). "Mutual Fund Performance". Journal of Business 39: 119-138.
    """
    returns = np.asarray(returns, dtype=float)
    if returns.ndim != 1 or not np.isfinite(returns).all():
        raise ValueError("Enter a one-dimensional series of finite returns.")
    if periods_per_year <= 0 or not np.isfinite(risk_free_rate):
        raise ValueError("Enter a positive frequency and a finite risk-free quote.")
    if returns.size < 2 or np.ptp(returns) == 0:
        return np.nan

    mean_excess = returns.mean() - risk_free_rate / periods_per_year
    volatility = returns.std(ddof=1)
    return (mean_excess / volatility) * np.sqrt(periods_per_year)
```

### README Files

Project README should include:

- Brief description of project purpose
- Installation instructions
- Quick start example
- Project structure overview
- How to run tests
- How to contribute
- License information

Module READMEs can provide additional context for complex subsystems.

### Methodology Documentation

For research projects, document:

- Research questions and hypotheses
- Data sources and preprocessing steps
- Model specifications and assumptions
- Parameter choices and sensitivity analysis
- Limitations and caveats
- References to papers and methods

This documentation proves essential for reproducibility and for writing up results.

## Make the result easy to inspect

Move repeated calculations from the notebook into named functions. Pass paths, dates and model settings as inputs so a reader can see which choices produced the result. Keep the notebook for the figures, comparisons and explanation.

Check boundary cases that matter for the financial calculation. Use a short return series with a known result and include an example with a missing observation. If the software encounters an input it cannot handle, report the file or setting that caused the error. Use version control to record changes to inputs or assumptions along with the corresponding change to the result.

Ask someone to rerun the analysis using only the documented inputs and commands. If they need to ask which file or step you used, record the answer for the next reader.

## Performance Considerations

Python is slower than compiled languages but fast enough for most financial applications with proper technique:

### Vectorisation

Use NumPy and pandas vectorised operations rather than Python loops:

```python
# Slow: Python loop
returns = []
for i in range(1, len(prices)):
    returns.append((prices[i] - prices[i-1]) / prices[i-1])

# Fast: Vectorised
returns = prices.pct_change()

# Or with NumPy
returns = np.diff(prices) / prices[:-1]
```

### Avoid DataFrame Manipulation in Loops

Repeated DataFrame operations in loops are slow. Batch operations when possible:

```python
# Slow: Growing DataFrame in loop
df = pd.DataFrame()
for symbol in symbols:
    data = load_data(symbol)
    df = pd.concat([df, data])

# Fast: Collect then concatenate once
dfs = []
for symbol in symbols:
    data = load_data(symbol)
    dfs.append(data)
df = pd.concat(dfs)
```

### Use Appropriate Data Types

Reduce memory usage and improve speed with appropriate dtypes:

```python
# Convert float64 to float32 when precision isn't critical
df['returns'] = df['returns'].astype('float32')

# Use categorical for repeated string values
df['sector'] = df['sector'].astype('category')

# Use appropriate integer types
df['volume'] = df['volume'].astype('int32')
```

### Profile Before Optimising

Use profiling to identify actual bottlenecks rather than guessing:

```python
import cProfile
import pstats

# Profile code
cProfile.run('expensive_function()', 'profile_stats')

# View results
p = pstats.Stats('profile_stats')
p.sort_stats('cumulative').print_stats(10)
```

Or use line_profiler for line-by-line analysis:

```bash
pip install line_profiler
kernprof -l -v script.py
```

### Consider Numba for Numerical Loops

Drawdown measures the fraction of wealth lost since its previous peak. Pass an array of portfolio values in pounds or a wealth index starting at 1. Include the starting value and assume there are no external cash flows. For example, a cumulative return of 5% corresponds to index wealth of 1.05. Use `1 + cumulative_returns` to prepare a decimal cumulative-return series for this calculation.

Check the result before comparing speed. If you use the optional Numba version, install `numba` in your project environment. The same function runs with NumPy alone if you remove the `@njit` decorator and the Numba import.

```python
import numpy as np
from numba import njit


@njit
def calculate_drawdowns(wealth):
    """Return decimal drawdowns for a one-dimensional wealth series."""
    if wealth.size == 0 or wealth[0] <= 0:
        raise ValueError("Include a positive starting value.")
    if not np.isfinite(wealth).all() or np.any(wealth < 0):
        raise ValueError("Enter finite, non-negative wealth values.")

    drawdowns = np.empty(wealth.size)
    peak = wealth[0]
    for i in range(wealth.size):
        peak = max(peak, wealth[i])
        drawdowns[i] = wealth[i] / peak - 1
    return drawdowns


wealth = np.array([1.0, 1.05, 0.9975])
np.testing.assert_allclose(calculate_drawdowns(wealth), [0.0, 0.0, -0.05])
```

## Implementation Exercises

### Exercise 1: Build Modular Backtesting Framework

Start with £100,000, no cash flows and two synthetic gross returns of +5% and −5%. Check that ending wealth is £99,750 before adding fees. Now deduct a £10 fee after the first period's gain and leave the second period's return unchanged. The second period starts at £104,990. It ends at £99,740.50. Explain why the change in ending wealth differs from the fee.

Build the accounting test around those two expected values. Then connect the test to your own signal and trade functions. This starter class reports unfinished methods as errors.

```python
# src/backtesting/engine.py
class Backtester:
    """Backtesting engine for trading strategies."""

    def __init__(self, initial_capital, transaction_cost):
        self.initial_capital = initial_capital
        self.transaction_cost = transaction_cost

    def run(self, prices, signals):
        """Run one backtest with the stated signal and trade dates."""
        raise NotImplementedError("Add the trading and accounting steps.")

    def get_results(self):
        """Return the trades, net returns and wealth path."""
        raise NotImplementedError("Return the results from a completed run.")
```

Report the trade dates, fee convention and output units alongside the checks. Once both checks pass, use a configuration file to change the fee and a command someone else can run to reproduce the report.

### Exercise 2: Implement Research Pipeline

Use the quick-start prices in a small dated file. Give your reader one command that loads the prices, rebalances at the first close and reports £105.00. Ask another student to run it from the file and the command alone. Then extend the same structure to an analysis with a fitted model.

```
data loading → preprocessing → feature engineering → 
model training → backtesting → performance analysis → reporting
```

Tasks:

- Separate concerns into modules
- Make each step testable independently
- Add logging at each stage
- Create configuration for parameters
- Generate automated reports
- Make entire pipeline reproducible
- Document methodology

### Exercise 3: Collaborative Development

Practice collaborative workflow:

Tasks:

- Create GitHub repository
- Set up project structure
- Write initial code and tests
- Invite collaborator
- Use branches for features
- Review each other's pull requests
- Resolve merge conflicts
- Use issues to track tasks
- Create releases with tags

### Exercise 4: Performance Optimisation

Take slow implementation and optimise:

Tasks:

- Profile code to identify bottlenecks
- Vectorise operations where possible
- Use appropriate data types
- Consider Numba for unavoidable loops
- Measure speed improvements
- Verify results unchanged
- Document tradeoffs

## Assessment Criteria

You have adequate implementation skills when you can:

1. **Write clean, maintainable code**: Follow Python best practices. Organise code logically. Write clear, documented functions.

2. **Use version control effectively**: Commit frequently with meaningful messages. Use branches for features. Collaborate through pull requests.

3. **Test code systematically**: Write unit tests, integration tests, and property-based tests. Achieve reasonable coverage. Tests catch bugs.

4. **Build modular systems**: Separate concerns appropriately. Create reusable components. Avoid tight coupling.

5. **Document work thoroughly**: Write clear docstrings. Document methodology and decisions. Make work reproducible.

6. **Optimise when needed**: Profile code to identify bottlenecks. Apply appropriate optimisation techniques. Verify correctness preserved.

If you can accomplish these tasks, implementation skills are adequate for professional-quality research. If not, identify specific gaps and address them.

---

*This resource reflects software engineering practices developed at Ulster University Business School's Centre for Finance and Responsible Technology for maintaining research code quality and reproducibility.*
