"""Figure for Chapter 8: gradient boosting step by step (squared error, trees of depth 2, learning rate 0.5)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY = "#4E79A7", "#F28E2B", "#8C8C8C"
DARK, SUB = "#404040", "#666666"

rng = np.random.default_rng(0)
x = np.sort(rng.uniform(0, 10, 60))
y = 20 + 6 * np.sin(x / 1.6) + 0.8 * x + rng.normal(0, 1.2, x.size)
X = x.reshape(-1, 1)
grid = np.linspace(0, 10, 400).reshape(-1, 1)
nu = 0.5

F = np.full(x.size, y.mean())                 # step 0: the mean
Fg = np.full(grid.shape[0], y.mean())
states = {0: (F.copy(), Fg.copy(), None)}
for m in range(1, 51):
    tree = DecisionTreeRegressor(max_depth=2).fit(X, y - F)   # tree fitted to the residuals
    if m == 1:
        first_tree = tree.predict(grid)
    F = F + nu * tree.predict(X)
    Fg = Fg + nu * tree.predict(grid)
    if m in (1, 3, 50):
        states[m] = (F.copy(), Fg.copy(), None)

fig, axes = plt.subplots(1, 4, figsize=(17, 3.9), sharey=True, gridspec_kw={"wspace": 0.08})
titles = {0: "Start: the mean", 1: "After 1 tree", 3: "After 3 trees", 50: "After 50 trees"}
for ax, m in zip(axes, [0, 1, 3, 50]):
    Fm, Fgm, _ = states[m]
    rmse = np.sqrt(np.mean((y - Fm)**2))
    if m < 50:
        ax.vlines(x, Fm, y, color=ORA, lw=1, alpha=0.8)      # residuals = what the next tree learns
    ax.scatter(x, y, s=12, color=GREY, zorder=3)
    ax.plot(grid, Fgm, color=BLUE, lw=2.2, zorder=4)
    ax.set_title(f"{titles[m]}  (training RMSE {rmse:.1f})", fontsize=10.5, color=DARK, weight="bold")
    ax.set_xlabel("input x", fontsize=9.5, color=SUB)
axes[0].set_ylabel("response y", fontsize=9.5, color=SUB)
axes[0].set_ylim(15, 35)
axes[0].text(0.3, 32.2, "orange: residuals –\nthe next tree is fitted to them", fontsize=8.5, color=ORA)
axes[3].text(0.3, 32.2, "follows single points:\nthe noise is being learned", fontsize=8.5, color=DARK)
fig.savefig("boosting-steps.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
for m in [0, 1, 3, 50]:
    print(m, round(float(np.sqrt(np.mean((y - states[m][0])**2))), 2))
print(y.min(), y.max())
