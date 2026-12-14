"""Black-Scholes closed-form prices and greeks for European options (no dividends)."""
import numpy as np
from scipy.stats import norm


def d1_d2(S0, K, r, sigma, T):
    """Return (d1, d2)."""
    # TODO: implement the two formulas from chapter 4
    raise NotImplementedError


def bs_price(S0, K, r, sigma, T, option="call"):
    """Black-Scholes price of a European call or put."""
    d1, d2 = d1_d2(S0, K, r, sigma, T)
    if option == "call":
        # TODO
        raise NotImplementedError
    elif option == "put":
        # TODO
        raise NotImplementedError
    raise ValueError("option must be 'call' or 'put'")


def bs_delta(S0, K, r, sigma, T, option="call"):
    """dV/dS. Call: N(d1). Put: N(d1) - 1."""
    # TODO
    raise NotImplementedError


def bs_vega(S0, K, r, sigma, T):
    """dV/dsigma (same for call and put): S0 * phi(d1) * sqrt(T), phi = norm.pdf."""
    # TODO
    raise NotImplementedError


def bs_gamma(S0, K, r, sigma, T):
    """d2V/dS2 (same for call and put): phi(d1) / (S0 * sigma * sqrt(T))."""
    # TODO
    raise NotImplementedError
