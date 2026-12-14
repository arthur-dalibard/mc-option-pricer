"""Plot 20 GBM paths. Output: figures/gbm_paths.png"""
import numpy as np
import matplotlib.pyplot as plt
from mcpricer.paths import simulate_gbm

rng = np.random.default_rng(42)
t, S = simulate_gbm(S0=100, r=0.03, sigma=0.2, T=1.0, n_steps=252, n_paths=20, rng=rng)

fig, ax = plt.subplots(figsize=(7, 3.6))
# TODO: plot each path against t (hint: ax.plot(t, S.T) plots every column at once)
# TODO: horizontal dashed line at S0, axis labels, title
fig.tight_layout()
fig.savefig("figures/gbm_paths.png", dpi=150)
