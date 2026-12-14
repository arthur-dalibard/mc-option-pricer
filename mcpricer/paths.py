"""Simulation of geometric Brownian motion under the risk-neutral measure."""
import numpy as np


def simulate_gbm(S0, r, sigma, T, n_steps, n_paths, rng=None):
    """
    Simulate GBM paths with the exact log-normal scheme.

    Returns
    -------
    t : array, shape (n_steps + 1,)       time grid from 0 to T
    S : array, shape (n_paths, n_steps + 1) simulated prices, S[:, 0] == S0
    """
    if rng is None:
        rng = np.random.default_rng()
    dt = T / n_steps
    t = np.linspace(0.0, T, n_steps + 1)

    Z = rng.standard_normal((n_paths, n_steps))
    log_returns = None   # TODO: (r - sigma^2/2) dt + sigma sqrt(dt) Z
    log_paths = None     # TODO: cumulative sum along axis=1, with a column of zeros in front
                         # hint: np.hstack([np.zeros((n_paths, 1)), ...]) or np.concatenate
    S = None             # TODO
    return t, S


def simulate_terminal(S0, r, sigma, T, n_paths, rng=None):
    """Simulate only S_T in one step (enough for European payoffs). Shape (n_paths,)."""
    # TODO: one line with rng.standard_normal(n_paths)
    raise NotImplementedError
