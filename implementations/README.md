# Worked implementations

Start with the [portfolio return calculation](../QUICKSTART.md#check-it-in-python). Once you have checked the £105 result by hand, see how the [implementation](portfolio_returns.py) and [tests](../tests/test_portfolio_returns.py) preserve the calculation. From the repository root, run this command with Python's standard library.

```bash
python3 -m unittest discover -s tests -v
```

Read the test for compounding and explain why two returns of equal size and opposite sign leave you with less wealth. Then choose the [lab or starter exercise](../exercises/README.md) that goes with your curriculum task. [Programming guide](../resources/programming-practices.md#run-your-first-test) · [Repository status](../STATUS.md)

If you contribute an example, state the financial question, document the data and assumptions, and give the commands needed to reproduce it. Include a small check that can catch an error before it reaches the full dataset. [Contribution guide](../CONTRIBUTING.md)
