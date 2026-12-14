"""Greeks by bump-and-reprice with common random numbers."""
import numpy as np


def mc_price_from_Z(S0, K, r, sigma, T, Z, option="call"):
    """MC price (float) for given draws Z. Reuse your step 4 helpers."""
    # TODO
    raise NotImplementedError


def mc_delta(S0, K, r, sigma, T, Z, h=1.0, option="call"):
    """Central-difference delta, same Z for both prices."""
    # TODO
    raise NotImplementedError


def mc_gamma(S0, K, r, sigma, T, Z, h=1.0, option="call"):
    """Central second difference."""
    # TODO
    raise NotImplementedError


def mc_vega(S0, K, r, sigma, T, Z, eps=0.01, option="call"):
    """Central-difference vega, per 1.00 of vol (divide by 100 for 'per vol point')."""
    # TODO
    raise NotImplementedError
