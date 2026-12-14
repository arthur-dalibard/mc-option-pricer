"""Monte Carlo pricing of European options."""
from dataclasses import dataclass
import numpy as np
from mcpricer.paths import simulate_terminal


@dataclass
class MCResult:
    price: float
    std_error: float
    n_paths: int

    @property
    def ci95(self):
        """95% confidence interval (low, high)."""
        # TODO
        raise NotImplementedError

    def __str__(self):
        lo, hi = self.ci95
        return f"{self.price:.4f} ± {1.96 * self.std_error:.4f} (95% CI [{lo:.4f}, {hi:.4f}], N={self.n_paths:,})"


def payoff(ST, K, option="call"):
    """Vectorised payoff at maturity."""
    # TODO: np.maximum(...) for call and put
    raise NotImplementedError


def mc_european(S0, K, r, sigma, T, n_paths, option="call", rng=None):
    """Price a European option by Monte Carlo. Returns an MCResult."""
    ST = simulate_terminal(S0, r, sigma, T, n_paths, rng)
    X = None  # TODO: discounted payoffs, one per path
    # TODO: price = mean of X; std_error = sample std (ddof=1) / sqrt(n_paths)
    raise NotImplementedError
