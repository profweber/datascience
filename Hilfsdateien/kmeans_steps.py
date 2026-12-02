"""Figure for Chapter 9: the k-means algorithm step by step (k = 3)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
COLS = ["#4E79A7", "#F28E2B", "#59A14F"]
GREY, DARK, SUB = "#8C8C8C", "#404040", "#666666"

rng = np.random.default_rng(1)
X = np.vstack([rng.normal(c, 0.55, size=(40, 2)) for c in [(0, 0), (4, 0.5), (2, 3.5)]])
C = np.array([[-0.5, 1.2], [0.8, -0.8], [3.0, 1.2]])      # poor starting centres

def assign(X, C):
    return np.argmin(((X[:, None, :] - C[None, :, :])**2).sum(axis=2), axis=1)

fig, axes = plt.subplots(1, 5, figsize=(18.5, 4.0), sharex=True, sharey=True, gridspec_kw={"wspace": 0.08})
ax = axes[0]
ax.scatter(X[:, 0], X[:, 1], s=12, color=GREY, alpha=0.7)
for j, c in enumerate(C):
    ax.plot(*c, marker="X", ms=13, color=COLS[j], mec="white")
ax.set_title("Start: 3 random centres", fontsize=10.5, color=DARK, weight="bold")

lab = assign(X, C)
ax = axes[1]
ax.scatter(X[:, 0], X[:, 1], s=12, c=[COLS[l] for l in lab], alpha=0.8)
for j, c in enumerate(C):
    ax.plot(*c, marker="X", ms=13, color=COLS[j], mec="white")
ax.set_title("Step 1: assign to nearest centre", fontsize=10.5, color=DARK, weight="bold")

Cn = np.array([X[lab == j].mean(axis=0) for j in range(3)])
ax = axes[2]
ax.scatter(X[:, 0], X[:, 1], s=12, c=[COLS[l] for l in lab], alpha=0.35)
for j in range(3):
    ax.annotate("", xy=Cn[j], xytext=C[j], arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.3))
    ax.plot(*C[j], marker="X", ms=10, color=COLS[j], alpha=0.4, mec="white")
    ax.plot(*Cn[j], marker="X", ms=13, color=COLS[j], mec="white")
ax.set_title("Step 2: move centres to the means", fontsize=10.5, color=DARK, weight="bold")

it = 1
C = Cn
while True:
    lab = assign(X, C)
    Cn = np.array([X[lab == j].mean(axis=0) for j in range(3)])
    it += 1
    if np.allclose(Cn, C):
        break
    C = Cn
ax = axes[3]
ax.scatter(X[:, 0], X[:, 1], s=12, c=[COLS[l] for l in lab], alpha=0.8)
for j, c in enumerate(C):
    ax.plot(*c, marker="X", ms=13, color=COLS[j], mec="white")
ax.set_title(f"Converged after {it} rounds –\nbut to a poor grouping", fontsize=10.5, color=DARK, weight="bold")

from sklearn.cluster import KMeans
km = KMeans(3, n_init=10, random_state=0).fit(X)
order = np.argsort(km.cluster_centers_[:, 0] + 10 * km.cluster_centers_[:, 1])
ax = axes[4]
ax.scatter(X[:, 0], X[:, 1], s=12, c=[COLS[int(np.where(order == l)[0][0])] for l in km.labels_], alpha=0.8)
for j, c in enumerate(km.cluster_centers_[order]):
    ax.plot(*c, marker="X", ms=13, color=COLS[j], mec="white")
ax.set_title("Best of 10 starts:\nthe three groups", fontsize=10.5, color=DARK, weight="bold")
for ax in axes:
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_aspect("equal")
fig.savefig("kmeans-steps.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
print(it)
