"""Figure for Chapter 9: idea of the Isolation Forest.
Random splits isolate an unusual point after few steps, a typical point only after many."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY = "#4E79A7", "#F28E2B", "#8C8C8C"
DARK, SUB = "#404040", "#666666"

rng = np.random.default_rng(5)
X = rng.normal(0, 1, size=(120, 2))
X = np.vstack([X, [[3.6, 3.0]]])                 # one unusual point
i_out, i_in = len(X) - 1, int(np.argmin((X[:-1]**2).sum(axis=1)))   # the outlier and the most central point

def isolate(i, seed):
    r = np.random.default_rng(seed)
    lo, hi = X.min(axis=0) - 0.3, X.max(axis=0) + 0.3
    idx = np.arange(len(X))
    lines = []
    while len(idx) > 1:
        f = r.integers(2)                          # random feature
        a, b = X[idx, f].min(), X[idx, f].max()
        thr = r.uniform(a, b)                      # random threshold within the current points
        if f == 0:
            lines.append(([thr, thr], [lo[1], hi[1]]))
        else:
            lines.append(([lo[0], hi[0]], [thr, thr]))
        side = X[i, f] <= thr
        idx = idx[(X[idx, f] <= thr) == side]
        if side:
            hi = hi.copy(); hi[f] = thr
        else:
            lo = lo.copy(); lo[f] = thr
    return lines, (lo, hi)

fig, axes = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw={"wspace": 0.12})
for ax, i, col, seed, title in [(axes[0], i_out, ORA, 2, "Unusual point"), (axes[1], i_in, BLUE, 2, "Typical point")]:
    lines, (lo, hi) = isolate(i, seed)
    ax.scatter(X[:, 0], X[:, 1], s=12, color=GREY, alpha=0.6)
    for k, (xs, ys) in enumerate(lines):
        ax.plot(xs, ys, color=col, lw=1.0, alpha=0.75)
    ax.add_patch(plt.Rectangle(lo, *(hi - lo), facecolor=col, alpha=0.18, edgecolor="none"))
    ax.plot(*X[i], "o", color=col, ms=8, mec="white")
    ax.set_title(f"{title}: isolated after {len(lines)} splits", fontsize=11, color=DARK, weight="bold")
    ax.set_xlim(X[:, 0].min() - 0.3, X[:, 0].max() + 0.3); ax.set_ylim(X[:, 1].min() - 0.3, X[:, 1].max() + 0.3)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    ax.set_xlabel("feature 1", fontsize=9.5, color=SUB); ax.set_ylabel("feature 2", fontsize=9.5, color=SUB)
fig.savefig("isolation-forest.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
# typical path lengths over many random trees
L_out = np.mean([len(isolate(i_out, s)[0]) for s in range(200)])
L_in = np.mean([len(isolate(i_in, s)[0]) for s in range(200)])
print(len(isolate(i_out,2)[0]), len(isolate(i_in,2)[0]), L_out, L_in)
