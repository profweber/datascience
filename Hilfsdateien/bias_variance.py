"""Figure for Chapter 6: bias and variance made visible.
The same model type is fitted to several training samples from the same process."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY = "#4E79A7", "#F28E2B", "#8C8C8C"
DARK, SUB = "#404040", "#666666"

f = lambda x: np.sin(1.6 * x) + 0.4 * x            # the true function, unknown in practice
xg = np.linspace(0, 4, 300)
rng = np.random.default_rng(4)
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.3), sharey=True, gridspec_kw={"wspace": 0.08})
for ax, deg, title in [(axes[0], 1, "Simple model (straight line): high bias, low variance"),
                       (axes[1], 7, "Flexible model (degree 7): low bias, high variance")]:
    fits = []
    for s in range(8):                              # 8 training samples of 20 points each
        x = np.sort(rng.uniform(0, 4, 20))
        y = f(x) + rng.normal(0, 0.35, x.size)
        p = np.polyfit(x, y, deg)
        fits.append(np.polyval(p, xg))
        ax.plot(xg, fits[-1], color=BLUE if deg == 1 else ORA, lw=1, alpha=0.55)
        if s == 0:
            ax.scatter(x, y, s=14, color=GREY, zorder=3, label="one training sample")
    ax.plot(xg, f(xg), color=DARK, lw=2.4, ls="--", label="true function")
    ax.plot(xg, np.mean(fits, axis=0), color=BLUE if deg == 1 else ORA, lw=2.8, label="average of the 8 fits")
    ax.set_title(title, fontsize=10.5, color=DARK, weight="bold")
    ax.set_xlabel("input x", fontsize=9.5, color=SUB)
    ax.set_ylim(-1.2, 3.4)
    ax.legend(fontsize=8.5, loc="upper left", frameon=False)
axes[0].set_ylabel("response y", fontsize=9.5, color=SUB)
fig.savefig("bias-variance.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
