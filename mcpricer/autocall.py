"""Monte Carlo pricing of a simple single-asset autocall."""
from dataclasses import dataclass
import numpy as np
from mcpricer.european import MCResult


@dataclass
class Autocall:
    obs_dates: tuple = (1.0, 2.0, 3.0)   # observation dates, in years
    autocall_level: float = 1.00         # as a fraction of S0
    coupon: float = 0.08                 # per year, paid as 100 * (1 + coupon * t) when called
    protection_level: float = 0.60       # European barrier, observed at maturity only
    notional: float = 100.0


def simulate_at_dates(r, sigma, dates, n_paths, rng):
    """Simulate S_t / S0 at the given dates (exact GBM). Shape (n_paths, len(dates))."""
    # TODO: time steps dt = np.diff((0,) + dates); log-returns; cumulative sum; exp
    raise NotImplementedError


def price_autocall(product, r, sigma, n_paths=200_000, rng=None, return_details=False):
    """
    Price the autocall by MC. Returns an MCResult.
    If return_details: also return the probability of each outcome
    (called at each date, capital returned at maturity, capital loss).
    """
    if rng is None:
        rng = np.random.default_rng()
    S = simulate_at_dates(r, sigma, product.obs_dates, n_paths, rng)
    pv = np.zeros(n_paths)
    alive = np.ones(n_paths, dtype=bool)

    for i, t in enumerate(product.obs_dates[:-1]):
        # TODO: early redemption at date t
        pass

    # TODO: last date: called at maturity (S >= autocall level), capital back (>= protection), or loss
    # TODO: build the MCResult; if return_details, compute the outcome probabilities with np.mean on masks
    raise NotImplementedError


def fair_coupon(product, r, sigma, target=100.0, n_paths=200_000, seed=0):
    """Coupon that makes the MC price equal to `target`. Use the same seed for every trial (why?)."""
    # TODO: bisection between 0% and 30%, or scipy.optimize.brentq
    raise NotImplementedError
