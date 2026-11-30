# Econometric Methods for Financial Data

A volatility forecast and a study of whether an exchange rule changed volatility ask different questions. The forecast needs a fair test on later observations. The policy study needs a credible account of what would have happened without the change. Use this guide to match a method to the question before you estimate it. [Econometric methods in the curriculum](../CURRICULUM.md#phase-2-econometric-methods-months-46)

## Preparation

You should be able to interpret a regression, a confidence interval and the assumptions behind them. Review matrix notation and maximum likelihood as needed. If financial time series are new to you, start by constructing returns and testing a simple forecast in the course lab. [Time series chapter and lab](../README.md#if-you-study-computer-science)

## Core Resources

### Analysis of Financial Time Series (Ruey S. Tsay)

Use the third edition. Start with Chapters 1–2 to measure returns and fit a benchmark forecast. For the volatility tasks, use Section 3.5 on GARCH and Sections 3.8–3.9 on asymmetric specifications. In Task 5, read Section 8.5 on unit roots and cointegration and Section 8.8 on pairs trading. Return to Chapter 5 when you work with trades and quotes, Chapter 10 for multivariate volatility and Chapter 11 for state-space models. [Publisher’s contents](https://www.wiley.com/en-us/analysis-of-financial-time-series-3rd-edition-p-9781118017098)

Reproduce one example on the same specification and data frequency. If your volatility fit differs from the book's, compare the return units and the model’s initial variance before investigating the optimiser. [GARCH exercise](#exercise-1-garch-model-estimation-and-diagnostics)

### Mostly Harmless Econometrics (Joshua Angrist & Jörn-Steffen Pischke)

Which comparison would tell you what a change in trading rules did to spreads? Start with Section 5.2 on differences-in-differences and write down the untreated outcome your comparison is meant to represent. For regression and instrumental variables, use Chapters 3–4. Explain why a proposed instrument would change treatment and what would justify the exclusion restriction. Chapter 6 develops sharp and fuzzy regression discontinuity. Use Section 8.2 when thinking about clustering and serial correlation in a panel. [Publisher’s contents](https://press.princeton.edu/books/ebook/9781400829828/mostly-harmless-econometrics-1) · [Differences-in-differences exercise](#exercise-4-differences-in-differences-analysis)

Scott Cunningham’s open *Causal Inference: The Mixtape* offers a second route through research designs with worked applications. [Author’s online text](https://mixtape.scunning.com/)

### The Elements of Statistical Learning (Hastie, Tibshirani & Friedman)

For Task 6, use Sections 3.4.1–3.4.2 of the second edition to see how ridge and lasso change a least-squares fit. Chapter 7 separates fitting, choosing a model and assessing its performance. Draw those three steps as a timeline before applying them to return prediction. For an extension, Chapters 9, 10 and 15 cover trees, boosting and random forests. Section 18.7 examines feature assessment when you test many predictors. [Authors’ contents](https://hastie.su.domains/ElemStatLearn/contents.pdf) · [Regularised regression exercise](#exercise-3-regularised-regression-for-return-prediction)

If you want to work through a smaller example first, use *An Introduction to Statistical Learning* by James and colleagues. The authors provide separate Python and R editions with labs. [Authors’ open books and labs](https://www.statlearning.com/home)

## Supplementary Resources

### Time Series Analysis (James Hamilton)

Use Chapters 3–4 for stationary ARMA processes and forecasting. Chapter 13 covers the Kalman filter and Chapter 14 covers the generalised method of moments. Use Chapters 17–18 for unit roots and Chapters 19–20 for cointegration. In Task 5, start with Chapter 19 if you need to see why a regression in price levels calls for different diagnostics from a regression in stationary returns. Chapter 21 covers time-series heteroskedasticity and Chapter 22 covers regime changes. [Publisher’s chapter list](https://www.jstor.org/stable/j.ctv14jx6sm)

### Econometric Analysis (William Greene)

Use the eighth edition to look up an estimator or check how its assumptions affect inference. Start with Chapter 9 for generalised least squares and heteroskedasticity, Chapter 11 for panel data, Chapter 13 for GMM and Chapter 14 for likelihood. Chapter 19 covers limited outcomes and sample selection. Chapters 20–21 cover serial correlation and nonstationarity. [Publisher’s contents](https://www.pearson.com/en-us/subject-catalog/p/econometric-analysis/P200000005909/9780134461366)

### Panel Data Econometrics (Manuel Arellano)

Use Chapters 2–3 to examine unobserved differences between firms and the assumptions behind an error-components model. When lagged outcomes or predetermined variables enter the model, turn to Chapters 7–8 and Appendix A on GMM. State which observations you can use as instruments and why the moment conditions might hold. [Oxford Academic contents](https://academic.oup.com/book/34755)

### Bayesian Econometric Methods (Chan, Koop, Poirier & Tobias)

In the second edition, Chapters 7–8 cover prediction and prior choice. Use Chapter 18 for state-space models and Chapter 19 for volatility. Compare forecasts under two defensible priors and report what changes in the predictive distribution. [Publisher’s contents](https://assets.cambridge.org/97811084/23380/frontmatter/9781108423380_frontmatter.pdf) · [Authors’ data and code](https://web.ics.purdue.edu/~jltobias/bayesmethods.html)

## What your comparison can establish

For inference, match the standard errors to the dependence in the data. Residual diagnostics help you understand which assumptions are under pressure. Heteroskedasticity and autocorrelation consistent (HAC) standard errors address some forms of dependence in inference. A conditional volatility model serves a different purpose when volatility itself is the quantity you want to predict.

For forecasting, define what the model could have known at each decision. Tune it on rolling or expanding windows and reserve later observations for evaluation. Where outcomes span several periods, check that the outcomes used in fitting have ended before the evaluation window begins. Compare a regularised or nonlinear model with an ordinary least squares or simple forecasting benchmark on the same dates. Report the gain and its uncertainty.

Before running the forecasting exercises, draw a timeline on paper. For one forecast, mark the last date used to fit the model, the last date used to choose its settings and the dates covered by the forecast outcome. If an outcome used in fitting still runs into the evaluation period, revise the split. Use that timeline when comparing the [time series lab](https://financialdatascience.co.uk/labs/lab03_time_series.html) with your own data.

For a causal claim, describe the institutional facts or research design that support the comparison. State how omitted variables, reverse causality or selection could change the interpretation. In a difference-in-differences design, for example, explain why the comparison group provides a credible account of how the treated group would have changed without the intervention.

When you search many specifications, record the tests and identify the family they belong to before choosing a multiple-testing adjustment. If the result informs portfolio weights, compare the allocation and its later performance with a simple benchmark and test sensitivity to estimation error. [Multiple testing and portfolio choice](../papers/essential-readings.md)

## Implementation Exercises

### Exercise 1: GARCH Model Estimation and Diagnostics

How much should yesterday's surprise change today's forecast of variance? Check one update before fitting any parameters. Use a zero-mean GARCH(1,1) model with Gaussian innovations for this exercise.

**First check.** In a synthetic daily example, yesterday's return residual was 0.02 in decimal units and yesterday's conditional variance was 0.0001 in squared decimal-return units. Set `omega = 0.00001`, `alpha = 0.1` and `beta = 0.8`. Predict today's variance. Then double yesterday's residual and explain how the forecast changes.

<details>
<summary>Worked check</summary>

The update is `0.00001 + 0.1 × 0.02² + 0.8 × 0.0001 = 0.00013`, giving daily volatility of about 1.14%. Doubling the residual quadruples its contribution to variance. The other terms stay fixed and the forecast rises to 0.00025, giving daily volatility of about 1.58%.

</details>

Use the same recursion to estimate the model on equity-index log returns.

```python
def garch11_estimation(returns):
    """
    Estimate GARCH(1,1) model using maximum likelihood.
    
    Parameters:
    returns: Array of daily log returns in an explicitly declared scale
    
    Returns:
    parameters: Estimated omega, alpha, beta
    conditional_variance: Estimated conditional variance series
    standardised_residuals: Residuals / sqrt(conditional_variance)
    loglikelihood: Log-likelihood value
    """
    # Your implementation here
    pass
```

1. Verify your variance path and Gaussian log-likelihood at a fixed parameter vector before optimising. To compare with `arch`, use the same observations, units, zero mean, Gaussian innovations and initial variance (backcast). Use the package's GARCH(1,1) settings with `p=1`, `o=0`, `q=1`, and disable automatic return rescaling if you set the units yourself. If you work in percentage points, the first hand check gives variance 1.3 in squared percentage points.
2. Fit the model with `omega > 0`, `alpha ≥ 0` and `beta ≥ 0`. For this exercise, seek a fit with `alpha + beta < 1` so the model has finite unconditional variance. Record the starting values, convergence status and any active bounds, then compare the variance path and maximised log-likelihood with the package fit. Compare standard errors only after matching their covariance estimator. A calculation from likelihood curvature corresponds to the package's classic covariance option, with the usual regularity conditions for that approximation.
3. Plot the standardised residuals and check their squared values for remaining serial dependence. Change the starting parameter guess and find out whether the optimiser returns to the same solution. [Volatility homework lab](https://financialdatascience.co.uk/labs/lab04_volatility_homework.html) · [arch model specification](https://arch.readthedocs.io/en/latest/univariate/introduction.html) · [arch fitting options](https://arch.readthedocs.io/en/latest/univariate/generated/generated/arch.univariate.base.ARCHModel.fit.html)

### Exercise 2: Cross-Validation for Time Series

Which outcomes had arrived when you fitted the forecast? Draw one fold before writing the splitter. Suppose you issue a forecast after the April close and each target runs for two months after its feature date. The February feature row has a target ending at the April close, so you can use it if the April close is already available. The March row's target ends in May. Mark where the March row belongs if you want to assess the April forecast as it could have been made at the time.

```python
def time_series_cv(X, y, model, window_type='rolling', train_size=252, test_size=20):
    """
    Cross-validation for time series maintaining temporal ordering.
    
    Parameters:
    X: Feature matrix
    y: Target variable
    model: Model class with fit and predict methods
    window_type: 'rolling' (fixed window) or 'expanding' (growing window)
    train_size: Number of dates in the initial training window
    test_size: Number of dates in the evaluation window
    
    Returns:
    predictions: Out-of-sample predictions
    metrics: Performance metrics for each fold
    """
    # Your implementation here
    pass
```

1. Implement rolling and expanding folds for forecasting equity returns. Split a panel by whole decision dates so that every asset observed on a date stays in the same fold. Before fitting, check that every training label was observable at that origin. In the example above, the March row can enter training only once its label is known.
2. Fit scaling, imputation and feature selection using the training rows within each fold. Compare the resulting dates and labels with a random row split. For a concrete contrast, show one record a random split could use despite its information arriving after the forecast origin.
3. Compare mean squared errors and directional accuracy on the same decision dates and securities. For a Sharpe ratio, first specify the trading rule that converts forecasts into positions, its costs and the excess-return convention. [Worked time series lab](https://financialdatascience.co.uk/labs/lab03_time_series.html)

### Exercise 3: Regularised Regression for Return Prediction

Apply regularisation methods to high-dimensional return prediction:

```python
def regularised_prediction(X_train, y_train, X_test, method='ridge', alpha=1.0):
    """
    Predict returns using regularised regression.
    
    Parameters:
    X_train: Training features
    y_train: Training returns
    X_test: Test features
    method: 'ridge', 'lasso', or 'elasticnet'
    alpha: Regularisation parameter
    
    Returns:
    predictions: Predicted returns
    coefficients: Estimated coefficients
    selected_features: Features with non-zero coefficients (for Lasso)
    """
    # Your implementation here
    pass
```

Use stock characteristics observable at each decision date to predict one-month-ahead returns. Tune ridge, lasso and elastic net with the date-based folds from [Exercise 2](#exercise-2-cross-validation-for-time-series), then compare them with ordinary least squares on the same later dates and securities. Report the out-of-sample errors and examine how lasso's selected features change across folds. If you want to judge whether a forecast is worth trading on, define the portfolio rule first and assess turnover, risk and returns after costs.

### Exercise 4: Differences-in-Differences Analysis

By how much did a regulatory change affect quoted spreads? Start with a common adoption date and one untreated comparison group. In a synthetic example, mean spreads in the last pre-policy period are 12 basis points for the treated group and 10 basis points for the comparison group. After the policy they are 9 and 11 basis points. What spread would parallel trends imply for the treated group in the absence of the policy? Calculate the difference-in-differences estimate, then say which part of your answer depends on that assumption.

<details>
<summary>Worked check</summary>

The comparison group's spread rose by 1 basis point, implying a counterfactual spread of 13 basis points for the treated group under parallel trends. The estimate is `9 − 13 = −4` basis points. If the two groups had spreads of 11 and 9 basis points in one earlier period, their observed pre-policy spread differences would both be 2 basis points. That observation can inform your design, but parallel trends concerns the unobserved change the treated group would have experienced after the policy. These group averages also provide no unit-level information for uncertainty estimation.

</details>

```python
def difference_in_differences(data, treatment_indicator, post_period, outcome_var, controls=None):
    """
    Estimate treatment effect using differences-in-differences.
    
    Parameters:
    data: Panel dataset with treatment and control groups
    treatment_indicator: Binary variable indicating treatment group
    post_period: Binary variable indicating post-treatment period
    outcome_var: Outcome variable of interest
    controls: Additional control variables
    
    Returns:
    did_estimate: Estimated change for the treated group relative to its comparison
    standard_error: Standard error clustered at appropriate level
    pretrend_diagnostics: Pre-treatment differences and their uncertainty
    """
    # Your implementation here
    pass
```

1. Choose a policy, outcome and comparison group. Give the units, the treatment and outcome dates, and the institutional reasons you expect the comparison group's change to represent the treated group's untreated change. Consider anticipation, spillovers, changes in sample composition and other events around adoption.
2. Plot pre-treatment differences with uncertainty where your design supports it. Use a placebo date to examine earlier movements. Assess what the data could detect and how differences of that size would affect your result. Failure to detect a pretrend can reflect low precision. [Roth on pretrend checks](https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf)
3. Report the estimated change with uncertainty at the level supported by the assignment and dependence structure. Explain how it changes with a defensible alternative comparison group. Keep the estimand and identifying assumptions alongside the estimate.

## Assessment Criteria

You have adequate econometric preparation when you can:

1. **Identify appropriate methods.** Choose an approach for the research question and justify it. Explain what assumptions it requires and which implications the data can help you assess.

2. **Implement estimators correctly**: Write code implementing major estimators (GARCH, Ridge/Lasso, GMM). Verify implementations against established libraries.

3. **Conduct proper inference**: Compute standard errors appropriately for data structure (clustering, HAC, bootstrap). Test hypotheses and interpret results.

4. **Evaluate model performance**: Implement appropriate validation procedures. Assess whether apparent performance reflects genuine signal or overfitting.

5. **Think critically about causality**: Distinguish association from causation. Identify threats to causal inference and strategies for addressing them.

6. **Communicate results clearly**: Present findings with appropriate caveats. Distinguish statistical significance from economic significance.

If you can accomplish these tasks, econometric preparation is adequate for quantitative research. If not, identify specific gaps and address them before proceeding.

---

*This resource reflects teaching experience at Ulster University Business School's Centre for Finance and Responsible Technology.*

