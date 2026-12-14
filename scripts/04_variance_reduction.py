"""Compare plain MC, antithetic and control variate. Output: a table + figures/variance_reduction.png"""
import numpy as np
from mcpricer.black_scholes import bs_price
from mcpricer.variance_reduction import mc_plain, mc_antithetic, mc_control_variate

S0, K, r, sigma, T = 100, 100, 0.03, 0.2, 1.0
N = 100_000
rng = np.random.default_rng(1)
Z = rng.standard_normal(N)

plain = mc_plain(S0, K, r, sigma, T, Z)
anti = mc_antithetic(S0, K, r, sigma, T, Z[: N // 2])     # same number of payoff evaluations
cv, b, rho = mc_control_variate(S0, K, r, sigma, T, Z)

# TODO: print a table: method | price | std error | variance reduction factor (plain SE^2 / method SE^2)
# TODO: figure: repeat each method 200 times with N = 10,000 (different seeds) and plot
#       histograms of (estimate - BS price), one colour per method
