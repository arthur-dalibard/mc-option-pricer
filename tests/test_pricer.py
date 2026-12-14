import numpy as np
from mcpricer.black_scholes import bs_price


def test_put_call_parity():
    for S0, K, r, sigma, T in [(100, 100, 0.03, 0.2, 1.0), (90, 110, 0.01, 0.35, 2.0)]:
        c = bs_price(S0, K, r, sigma, T, "call")
        p = bs_price(S0, K, r, sigma, T, "put")
        # TODO: assert that c - p equals S0 - K*exp(-rT) (use np.isclose)


# You will add more tests in the next steps: MC price inside the confidence interval, etc.
