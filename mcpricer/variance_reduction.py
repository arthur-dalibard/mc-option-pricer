"""Variance reduction for the European call: antithetic variates and control variate."""
import numpy as np
from mcpricer.european import MCResult, payoff


def terminal_from_Z(S0, r, sigma, T, Z):
    """S_T for given normal draws Z (so we control which random numbers are used)."""
    # TODO
    raise NotImplementedError


def mc_plain(S0, K, r, sigma, T, Z, option="call"):
    """Plain MC using the draws Z. Returns MCResult."""
    # TODO
    raise NotImplementedError


def mc_antithetic(S0, K, r, sigma, T, Z, option="call"):
    """Antithetic MC using the draws Z (and -Z). Returns MCResult with n_paths = len(Z) pairs."""
    # TODO: discounted payoffs with Z and with -Z, average them pairwise, then mean and std error of the pairs
    raise NotImplementedError


def mc_control_variate(S0, K, r, sigma, T, Z, option="call"):
    """Control variate with Y = e^{-rT} S_T, E[Y] = S0. Returns (MCResult, b, correlation)."""
    # TODO
    raise NotImplementedError
