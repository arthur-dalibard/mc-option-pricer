"""Martingale check of the discounted price. Output: figures/martingale.png"""
import numpy as np
import matplotlib.pyplot as plt
from mcpricer.paths import simulate_gbm

S0, r, sigma, T = 100, 0.03, 0.2, 5.0          # 5 years, to make the drift visible
rng = np.random.default_rng(7)
t, S = simulate_gbm(S0, r, sigma, T, n_steps=60, n_paths=100_000, rng=rng)   # monthly steps

discounted = None       # TODO: e^{-rt} * S, using broadcasting (t has shape (61,), S has (100000, 61))
mean_S = None           # TODO: mean across paths for each date (axis=0)
mean_disc = None        # TODO
se_disc = None          # TODO: standard error across paths for each date

fig, ax = plt.subplots(figsize=(7, 3.6))
# TODO: plot mean_S and the curve S0*exp(r t); plot mean_disc with a shaded 95% band; dashed line at S0
fig.tight_layout()
fig.savefig("figures/martingale.png", dpi=150)
