import pytest as pt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


rng = np.random.default_rng(50505)
Z=rng.standard_normal(1000000)

print(Z.mean())
print(Z.std(ddof=1))
mask = Z > 1.96
print(mask.sum()/len(Z))

M=np.exp(Z).mean()
print(M)
print(np.exp(1/2))