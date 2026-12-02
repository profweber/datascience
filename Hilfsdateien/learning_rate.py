"""Figure for Chapter 12: gradient descent on a one-dimensional loss with three learning rates."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY = "#4E79A7", "#F28E2B", "#8C8C8C"
DARK, SUB = "#404040", "#666666"

loss = lambda w: (w - 3) ** 2          # minimum at w = 3
grad = lambda w: 2 * (w - 3)
ww = np.linspace(-2.8, 8.8, 300)
fig, axes = plt.subplots(1, 3, figsize=(13, 3.6), sharey=True, gridspec_kw={"wspace": 0.08})
for ax, eta, title in [(axes[0], 0.05, "η = 0.05: too small – slow"),
                       (axes[1], 0.3, "η = 0.3: good – fast convergence"),
                       (axes[2], 1.05, "η = 1.05: too large – diverges")]:
    w = [0.0]
    for _ in range(6):
        w.append(w[-1] - eta * grad(w[-1]))
    w = np.array(w)
    ax.plot(ww, loss(ww), color=GREY, lw=1.5)
    ax.plot(w, loss(w), color=ORA, lw=1.2, marker="o", ms=5, zorder=3)
    ax.annotate("start", (w[0], loss(w[0])), xytext=(6, 4), textcoords="offset points", fontsize=9, color=DARK)
    ax.set_title(title, fontsize=10.5, color=DARK, weight="bold")
    ax.set_xlabel("weight w", fontsize=9.5, color=SUB)
    ax.set_xlim(-2.8, 8.8); ax.set_ylim(-1, 36)
    print(eta, np.round(w, 2), np.round(loss(w), 2))
axes[0].set_ylabel("loss  L(w) = (w − 3)²", fontsize=9.5, color=SUB)
fig.savefig("learning-rate.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
