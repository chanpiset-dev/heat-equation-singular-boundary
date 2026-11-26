"""Generate the normalized characteristic curves used in Chapter 8."""
from math import exp, lgamma, log
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def log_coefficient(d, alpha):
    return (
        log(2)
        + lgamma((d - alpha) / 2)
        + lgamma((alpha + 1) / 2)
        - lgamma(alpha / 2)
        - lgamma((d - alpha - 1) / 2)
    )


fraction = np.linspace(0, 1, 401)
fig, ax = plt.subplots(figsize=(5.8, 2.8))
for dimension in (3, 4, 6):
    width = dimension - 2
    peak = log_coefficient(dimension - 1, width / 2)
    values = [0.0]
    values += [
        exp(log_coefficient(dimension - 1, width * x) - peak)
        for x in fraction[1:-1]
    ]
    values.append(0.0)
    assert np.allclose(values, values[::-1])
    assert np.argmax(values) == (len(fraction) - 1) // 2
    ax.plot(fraction, values, label=f"$N={dimension}$")

ax.set(xlabel=r"$\alpha/(N-2)$", ylabel=r"$\mathcal{C}_N(\alpha)/\lambda_N$",
       xlim=(0, 1), ylim=(0, 1.05))
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).parent / "figures" / "characteristic.pdf")
