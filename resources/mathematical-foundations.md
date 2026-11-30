# Mathematical Foundations for Quantitative Finance

A portfolio's risk depends on how its assets move together. Start by calculating the variance of a two-asset portfolio by hand, then express the same calculation with a covariance matrix. That step gives linear algebra a purpose. Use simulation in the same way to connect probability and calculus to the methods they support. [Curriculum foundations](../CURRICULUM.md#phase-1-foundations-months-13)

## Preparation

Review derivatives and integrals, matrix operations and basic probability as the exercises call for them. Begin with Strang for linear algebra or Resnick for probability. Use Shreve when you need continuous-time models for pricing and hedging.

## Core Resources

### Stochastic Calculus for Finance II (Steven Shreve)

What must your price simulation reproduce before you use it to value an option? Chapters 1–2 develop the probability and conditioning you need. Chapter 3 introduces Brownian motion and Chapter 4 develops stochastic calculus. Simulate a geometric Brownian motion after Chapter 4. When pricing a European option in the Black–Scholes–Merton model, use the risk-neutral drift from Chapter 5 and discount the simulated payoffs. Compare their mean discounted value with the analytic price at the same inputs. For a discrete tree, use Volume I and check convergence as you refine the tree. [Volume II contents](https://link.springer.com/book/9780387401010) · [Volume I, The Binomial Asset Pricing Model](https://link.springer.com/book/10.1007/978-0-387-22527-2) · [Simulation exercise](#exercise-1-simulating-stochastic-processes)

### Introduction to Linear Algebra (Gilbert Strang)

Use the fifth edition. Start with dot products in Chapter 1 and matrix equations and subspaces in Chapters 2–3. For regression, read Sections 4.2–4.3 on projection and least squares. For portfolio risk, use Sections 6.4–6.5 to study symmetric and positive definite matrices. In Section 7.3, Strang uses the singular value decomposition for principal component analysis (PCA). Compare that decomposition with the eigenvectors of the covariance matrix you construct in the exercise. [Author’s contents and study materials](https://math.mit.edu/~gs/linearalgebra/ila5/indexila5.html) · [PCA exercise](#exercise-2-principal-component-analysis-from-scratch)

### A Probability Path (Sidney Resnick)

What happens to the average return in a simulation when you increase the number of observations? Chapter 5 develops expectation, Chapter 6 distinguishes modes of convergence, and Chapters 7 and 9 cover laws of large numbers and the central limit theorem. Use those chapters to state which assumptions each result needs before you run the [convergence exercise](#exercise-4-monte-carlo-convergence). For forecasting, read Chapter 10 on conditional expectation and martingales. Write down what information the forecast may use and explain why its value can depend on the realised information. [Publisher’s contents](https://link.springer.com/book/10.1007/978-0-8176-8409-9)

## Supplementary Resources

### Numerical Methods in Finance and Economics (Paolo Brandimarte)

In the second edition, Chapter 3 covers solving linear systems. Use Chapter 4 when choosing how many Monte Carlo replications to run and Chapter 6 when working with a convex portfolio problem. Chapter 8 applies Monte Carlo to option pricing. The examples use MATLAB. If you implement one in Python, identify the inputs and a small case where you already know the result. [Publisher’s contents](https://onlinelibrary.wiley.com/resolve/openurl?genre=book&isbn=9780470080498)

### Probability and Statistics for Finance (Svetlozar Rachev et al.)

Use Chapter 12 to compare distributions used for financial data, including the normal inverse Gaussian and alpha-stable distributions. Before using a fitted distribution for a risk calculation, check whether the moment you need exists under that specification. [Publisher’s chapter guide](https://catalogimages.wiley.com/images/db/pdf/9780470400937.excerpt.pdf)

### Mathematical Statistics (Jun Shao)

Use the second edition for the theory behind a calculation you have already tried. Chapter 2 introduces the fundamentals of inference, Chapter 4 covers estimation in parametric models, and Chapters 6–7 cover hypothesis tests and confidence sets. When you look up an asymptotic result, write down the conditions for the particular estimator or procedure. [Publisher’s contents](https://link.springer.com/book/10.1007/b97553)

## Check the mathematics in a small case

**Illustration.** Two assets have annual return standard deviations of 10% and 20% and a correlation of 0.25. Allocate half to each. Calculate the covariance, then predict what happens to portfolio volatility if only the correlation falls to zero.

The covariance is 0.25 × 0.10 × 0.20 = 0.005 in squared return units. For equal weights the variance is 0.25 × 0.10² + 0.25 × 0.20² + 2 × 0.25 × 0.005 = 0.015. Its square root gives annual volatility of about 12.25%. At zero correlation the covariance term drops out and volatility falls to about 11.18%. Reproduce both answers with the quadratic form wᵀΣw. Then use the optimisation exercise to see how a change to the covariance matrix affects the chosen weights. [Portfolio optimisation exercise](#exercise-3-portfolio-optimisation-using-matrix-notation)

Use simulation to see what a mathematical result predicts. For a convergence result, write down the conditions first, then simulate one case that meets them and one that breaks a condition. The simulation illustrates the result and helps identify where your calculation or intuition has gone astray.

Return to these tools as you need them. Use projection and matrix algebra for regression, conditional expectation for forecasting, and stochastic calculus when you study continuous-time pricing. [Econometric methods](econometric-methods.md) · [Advanced topics](advanced-topics.md)

## Implementation Exercises

### Exercise 1: Simulating Stochastic Processes

Simulate the price of an asset under geometric Brownian motion using Shreve's Chapter 4. State the initial price, horizon in years, annual drift and annual volatility. Set a random seed and record the number of simulated paths separately from the number of steps in each path.

```python
def gbm_path(S0, mu, sigma, T, steps):
    """
    Simulate geometric Brownian motion path.
    
    Parameters:
    S0: Initial value
    mu: Drift parameter
    sigma: Volatility parameter
    T: Time horizon
    steps: Number of time steps
    
    Returns:
    Array of simulated values
    """
    # Your implementation here
    pass
```

Compare the simulated mean terminal price with `S0 * exp(mu * T)`, and the variance of terminal log prices with `sigma**2 * T`. For the mean, report the Monte Carlo standard error across independent paths alongside the discrepancy. Plot sample paths and compare the sampled terminal log returns with their normal distribution. Then vary the number of steps at a fixed horizon. With exact log-price increments, the terminal distribution is the same for every step count. If you use an Euler approximation in price levels, investigate how its error changes as you shorten the step.

### Exercise 2: Principal Component Analysis from Scratch

Which portfolio exposures move together once you put each asset's returns on a comparable scale? Implement correlation PCA by centring and scaling each return series, then decomposing its covariance matrix.

```python
def pca_eigenvalue(X, n_components):
    """
    Principal component analysis using eigenvalue decomposition.
    
    Parameters:
    X: Standardised data matrix from the fitting sample (n_samples, n_features)
    n_components: Number of components to return
    
    Returns:
    components: Principal component vectors
    explained_variance: Variance explained by each component
    transformed_data: Data projected onto principal components
    """
    # Your implementation here
    pass
```

**First check.** In four synthetic periods, asset A earns −2%, −1%, 1% and 2%, while asset B earns −3%, −6%, 6% and 3%. Use the same observations for both assets. Compute the correlation by hand and predict how much of the standardised variance the first component explains.

<details>
<summary>Worked check</summary>

The correlation is 0.8. The correlation matrix has ones on the diagonal and 0.8 off it. The equal-loading direction has eigenvalue 1.8 and the opposite-loading direction has eigenvalue 0.2. The first component therefore explains 90% of their standardised variance. Multiply B's returns by two and check whether the share changes after standardisation.

</details>

Divide each centred column by its sample standard deviation (`ddof=1`). Set aside constant columns, which have no defined correlation. Use this same standardised matrix for your decomposition and `sklearn.decomposition.PCA`, with whitening disabled. Compare the explained variances in descending order and compare component directions up to a sign change. If eigenvalues are tied, compare the subspace spanned by the tied components. Then use aligned equity returns to find how many components account for 90% of variance and examine what happens when two series are almost collinear. [scikit-learn PCA documentation](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)

### Exercise 3: Portfolio Optimisation Using Matrix Notation

How much of each asset would you hold to minimise portfolio risk? Before estimating inputs from market data, reuse the synthetic two-asset example above. Keep the portfolio fully invested, require non-negative weights and omit a return target for this check.

<details>
<summary>Worked check</summary>

Let `w` be the weight in the first asset and `1 − w` the weight in the second. The annual variance in squared decimal-return units is `0.01w² + 0.04(1 − w)² + 2(0.005)w(1 − w)`. Differentiating gives a minimum at `w = (0.04 − 0.005) / (0.01 + 0.04 − 2 × 0.005) = 0.875`. The weights are 87.5% and 12.5%, and annual volatility is about 9.68%. Now set only the correlation to zero. Predict which weight rises before recalculating.

</details>

Once your solver reproduces the check, implement the return-target version of the problem.

```python
def markowitz_portfolio(mu, Sigma, target_return=None):
    """
    Minimise variance for a fully invested, long-only portfolio.
    
    Parameters:
    mu: Expected returns (n_assets,)
    Sigma: Covariance matrix (n_assets, n_assets)
    target_return: Exact expected return, or None for the minimum-variance portfolio
    
    Returns:
    weights: Optimal portfolio weights
    portfolio_return: Expected return
    portfolio_std: Portfolio standard deviation
    """
    # Your implementation here
    pass
```

Estimate the mean and covariance of historical returns at a common frequency. Find the minimum-variance portfolio before tracing the upper, efficient branch of the frontier. Compare long-only and long-short solutions, with the same units and return targets and with any leverage limits stated. Change one mean or covariance input and explain why the weights move. If the solver fails, check that the target is feasible and that the covariance matrix is sufficiently well conditioned. [How to test the frontier](programming-practices.md#testing-quantitative-finance-code)

### Exercise 4: Monte Carlo Convergence

How does the spread of the sample mean change when you collect four times as many observations? Illustrate the law of large numbers and the central limit theorem using independent simulated samples. Fix a seed and record the sample sizes and the number of replications at each size.

```python
def monte_carlo_convergence(distribution, n_samples_range):
    """
    Demonstrate convergence properties via Monte Carlo.
    
    Parameters:
    distribution: Function that generates random samples
    n_samples_range: List of sample sizes to test
    
    Returns:
    results: Table of simulated sample means for each sample size
    """
    # Your implementation here
    pass
```

Start with independent standard normal draws. The theoretical standard deviation of the sample mean falls from 0.2 at sample size 25 to 0.1 at sample size 100. Both figures use the same units as the original draws. Compare them with the standard deviations of your simulated means, and rerun with more replications if the simulation estimates vary appreciably.

Next use Student's t draws with three degrees of freedom, scaled to variance one. Which feature of the sample means changes even though the theoretical standard deviation at each sample size stays the same? Finally, try standard Cauchy draws. Their population mean is undefined and their sample mean has the same distribution at every sample size. Compare medians and interquartile ranges of the replicate means in this case. Explain which conditions of the finite-variance comparison have changed.

## Assessment Criteria

You have adequate mathematical preparation when you can:

1. **Simulate and reason about stochastic processes**: Implement Brownian motion, geometric Brownian motion, Ornstein-Uhlenbeck process. Use simulation to check the properties you expect under each model. Explain why they hold.

2. **Manipulate matrices confidently**: Implement operations using matrix notation. Recognise when covariance matrices become ill-conditioned. Apply eigenvalue and SVD methods appropriately.

3. **Apply probability theory to financial problems**: Compute expectations and variances for portfolio returns. Apply conditional expectation correctly. Understand martingale property and implications.

4. **Compare numerical and theoretical results.** Simulate a case that meets the assumptions and compare its output with the prediction. Change one assumption and explain whether the prediction still applies.

5. **Diagnose implementation problems**: When numerical methods fail, identify whether issue is mathematical (problem is ill-posed), computational (numerical instability), or coding error.

If you can accomplish these tasks, mathematical foundations are adequate for proceeding to econometric methods and implementation. If not, identify specific gaps and address them before continuing.

## Further Reading

For students wanting deeper mathematical preparation:

**Probability Theory**: *Probability: Theory and Examples* (Durrett) provides comprehensive measure-theoretic treatment. More advanced than needed for most applications, but valuable reference.

**Stochastic Processes**: *Brownian Motion and Stochastic Calculus* (Karatzas & Shreve) is definitive rigorous treatment. Appropriate for PhD students specialising in mathematical finance, excessive for most practitioners.

**Linear Algebra**: *Matrix Computations* (Golub & Van Loan) covers numerical linear algebra comprehensively. Essential for understanding computational issues in portfolio optimisation and factor models.

**Optimisation**: *Convex Optimization* (Boyd & Vandenberghe) provides rigorous foundations. Key results (KKT conditions, duality) appear throughout portfolio theory and risk management.

These advanced resources become valuable after establishing foundations, particularly when encountering specific technical problems requiring deeper theoretical understanding.

---

*This resource reflects teaching experience at Ulster University Business School's Centre for Finance and Responsible Technology. Questions or suggestions welcome via repository issues.*

