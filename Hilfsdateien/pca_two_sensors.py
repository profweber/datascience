"""Figure for Chapter 9: PCA of two correlated, standardised sensors.
Left: data, loadings (directions of PC 1 and PC 2) and one observation.
Right: the same data in the new coordinates (scores)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY = "#4E79A7", "#F28E2B", "#8C8C8C"
DARK, SUB = "#404040", "#666666"

rng = np.random.default_rng(3)
r = 0.84                                              # correlation of the two furnace temperatures
w = rng.normal(size=(300, 2))
w = (w - w.mean(axis=0)) @ np.linalg.inv(np.linalg.cholesky(np.cov(w.T, bias=True))).T   # exactly uncorrelated
z = w @ np.linalg.cholesky(np.array([[1, r], [r, 1]])).T   # exactly standardised, correlation exactly r
v1 = np.array([1, 1]) / np.sqrt(2)                    # loadings of PC 1 and PC 2
v2 = np.array([-1, 1]) / np.sqrt(2)
t = np.c_[z @ v1, z @ v2]                             # scores
lam = t.var(axis=0)
share = lam / lam.sum()
obs = np.array([1.2, 0.8])                            # the example observation of the text
t_obs = np.array([obs @ v1, obs @ v2])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw={"wspace": 0.28})
ax1.scatter(z[:, 0], z[:, 1], s=9, color=GREY, alpha=0.55)
for v, name, col in [(v1, "PC 1", BLUE), (v2, "PC 2", ORA)]:
    ax1.annotate("", xy=2.3 * v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.4))
    ax1.text(*(2.75 * v), f"{name}\nloadings ({v[0]:+.2f}, {v[1]:+.2f})", color=col, fontsize=9,
             ha="center", va="center", bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.5))
ax1.plot(*obs, "o", color=DARK, ms=6)
foot = t_obs[0] * v1
ax1.plot([obs[0], foot[0]], [obs[1], foot[1]], color=DARK, ls="--", lw=1.2)
ax1.plot(*foot, "s", color=BLUE, ms=6)
ax1.annotate("observation z = (1.2, 0.8)", obs, xytext=(1.6, 0.25), textcoords="data", fontsize=9, color=DARK, arrowprops=dict(arrowstyle="-", color=DARK, lw=0.8),
             bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.5))
ax1.annotate(f"projection onto PC 1:\nscore = distance from 0 = {t_obs[0]:.2f}", foot, xytext=(1.25, -1.9), textcoords="data",
             fontsize=9, color=BLUE, arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8),
             bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=1.5))
ax1.set(xlim=(-3.6, 3.6), ylim=(-3.6, 3.6), aspect="equal")
ax1.set_xlabel("sensor 1 (standardised)", fontsize=9.5, color=SUB)
ax1.set_ylabel("sensor 2 (standardised)", fontsize=9.5, color=SUB)
ax1.set_title("Original coordinates: two correlated sensors", fontsize=11, color=DARK, weight="bold")
ax1.axhline(0, color=GREY, lw=0.6); ax1.axvline(0, color=GREY, lw=0.6)

ax2.scatter(t[:, 0], t[:, 1], s=9, color=GREY, alpha=0.55)
ax2.plot(*t_obs, "o", color=DARK, ms=6)
ax2.annotate(f"the same observation:\nscores ({t_obs[0]:.2f}, {t_obs[1]:.2f})", t_obs, xytext=(-30, -48), textcoords="offset points",
             fontsize=9, color=DARK, bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.5))
ax2.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), aspect="equal")
ax2.axhline(0, color=GREY, lw=0.6); ax2.axvline(0, color=GREY, lw=0.6)
ax2.set_xlabel(f"score on PC 1: common level  ({share[0]:.0%} of the variance)", fontsize=9.5, color=BLUE)
ax2.set_ylabel(f"score on PC 2: difference  ({share[1]:.0%})", fontsize=9.5, color=ORA)
ax2.set_title("New coordinates: scores", fontsize=11, color=DARK, weight="bold")
fig.savefig("pca-two-sensors.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
print(share, t_obs)
