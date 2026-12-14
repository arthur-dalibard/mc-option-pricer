"""Convergence of the MC price to Black-Scholes. Output: figures/convergence.png"""
import numpy as np
import matplotlib.pyplot as plt
from mcpricer.black_scholes import bs_price
from mcpricer.european import mc_european

S0, K, r, sigma, T = 100, 100, 0.03, 0.2, 1.0
bs = bs_price(S0, K, r, sigma, T)
rng = np.random.default_rng(2026)

Ns = np.unique(np.logspace(2, 6, 25).astype(int))   # from 100 to 1,000,000 paths
prices, errors = [], []
for N in Ns:                                         # a loop over N values is fine; never over paths
    res = mc_european(S0, K, r, sigma, T, N, rng=rng)
    # TODO: store res.price and res.std_error

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.6))
# TODO left panel: price vs N (log x-axis), shaded 95% band (ax1.fill_between), BS as dashed line
# TODO right panel: std error vs N on log-log axes, plus a reference line proportional to 1/sqrt(N)
fig.tight_layout()
fig.savefig("figures/convergence.png", dpi=150)
