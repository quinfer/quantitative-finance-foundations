"""Portfolio return checks for the synthetic quick-start example."""

from math import isfinite, prod
from statistics import mean


def equal_weight_period_returns(closes):
    """Return one simple return per period, with equal weights at each start.

    Each close contains positive prices in pounds per share in the same asset
    order. Assume fractional shares, with no trades between closes, dividends,
    splits or trading costs.
    """
    if len(closes) < 2:
        raise ValueError("Enter at least two closes.")
    asset_count = len(closes[0])
    if asset_count == 0 or any(len(close) != asset_count for close in closes):
        raise ValueError("Enter the same number of assets at each close.")
    if any(not isfinite(price) or price <= 0 for close in closes for price in close):
        raise ValueError("Enter finite, positive closing prices.")

    period_returns = []
    for earlier, later in zip(closes, closes[1:]):
        asset_returns = [end / start - 1 for start, end in zip(earlier, later)]
        period_returns.append(mean(asset_returns))
    return period_returns


def compound_wealth(initial_wealth, net_returns):
    """Compound decimal net simple returns on a starting value in pounds.

    The returns use the previous period's ending wealth as their base. There
    are no external contributions or withdrawals.
    """
    return initial_wealth * prod(1 + period_return for period_return in net_returns)
