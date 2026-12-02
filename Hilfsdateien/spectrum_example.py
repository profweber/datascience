"""Figures for Chapter 10: (1) a signal of two sines and its amplitude spectrum,
(2) leakage and the Hann window, (3) kurtosis of noise vs. impacts."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, ORA, GREY, GREEN = "#4E79A7", "#F28E2B", "#8C8C8C", "#59A14F"
DARK, SUB = "#404040", "#666666"

# (1) two sines plus noise
fs, T = 1000, 1.0
t = np.arange(0, T, 1 / fs); N = len(t)
rng = np.random.default_rng(0)
x = 1.0 * np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 120 * t) + rng.normal(0, 0.3, N)
X = np.fft.rfft(x); f = np.fft.rfftfreq(N, 1 / fs); A = 2 * np.abs(X) / N
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 3.8), gridspec_kw={"wspace": 0.22})
ax1.plot(t[:100] * 1000, x[:100], color=GREY, lw=1.2)
ax1.set(xlabel="time (ms)", ylabel="signal")
ax1.set_title("Time domain: 50 Hz + 120 Hz + noise", fontsize=10.5, color=DARK, weight="bold")
ax2.plot(f[1:], A[1:], color=BLUE, lw=1.2)
for fp in (50, 120):
    k = int(round(fp * T))
    ax2.annotate(f"{fp} Hz: amplitude {A[k]:.2f}", (fp, A[k]), xytext=(12, -4), textcoords="offset points", fontsize=9, color=DARK)
ax2.set(xlabel="frequency (Hz)", ylabel="amplitude", xlim=(0, 250))
ax2.set_title("Frequency domain: amplitude spectrum (Δf = 1 Hz)", fontsize=10.5, color=DARK, weight="bold")
fig.savefig("spectrum-example.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
print("peaks", A[50].round(3), A[120].round(3), "noise floor", np.median(A[1:]).round(3))

# (2) leakage
fig, ax = plt.subplots(figsize=(10, 3.8))
for fp, win, col, lab in [(50.0, False, GREY, "50 Hz: whole number of periods"),
                          (50.5, False, ORA, "50.5 Hz, no window: leakage"),
                          (50.5, True, BLUE, "50.5 Hz, Hann window")]:
    s = np.sin(2 * np.pi * fp * t)
    w = np.hanning(N) if win else np.ones(N)
    As = 2 * np.abs(np.fft.rfft(s * w)) / w.sum()          # divide by the window sum: correct amplitude
    ax.semilogy(f, np.maximum(As, 1e-6), color=col, lw=1.6, marker="o", ms=3, label=lab)
ax.set(xlim=(30, 70), ylim=(1e-4, 2), xlabel="frequency (Hz)", ylabel="amplitude (log scale)")
ax.legend(fontsize=9, frameon=False, loc="upper right")
ax.set_title("Leakage: a sine of amplitude 1, analysed over 1 s", fontsize=10.5, color=DARK, weight="bold")
fig.savefig("leakage.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)

# (3) kurtosis
t2 = np.arange(0, 0.2, 1 / 12000)
noise = np.random.default_rng(3).normal(0, 1, t2.size)
imp = np.zeros(t2.size)
for t0 in np.arange(0.003, 0.2, 1 / 162):                  # impacts at about 162 Hz
    k = t2 >= t0
    imp[k] += 6 * np.exp(-(t2[k] - t0) * 3000) * np.sin(2 * np.pi * 3000 * (t2[k] - t0))
sig2 = 0.75 * noise + imp
sig1 = noise * np.sqrt(np.mean(sig2**2))                   # same RMS as the impact signal
fig, axes = plt.subplots(1, 2, figsize=(12.5, 3.4), sharey=True, gridspec_kw={"wspace": 0.06})
for ax, s, col, name in [(axes[0], sig1, GREY, "Random vibration"), (axes[1], sig2, ORA, "Vibration with short impacts")]:
    ax.plot(t2 * 1000, s, color=col, lw=0.6)
    rms = np.sqrt(np.mean(s**2)); kurt = stats.kurtosis(s); cf = np.max(np.abs(s)) / rms
    ax.set_title(f"{name}\nRMS {rms:.2f}   crest factor {cf:.1f}   kurtosis {kurt:.1f}", fontsize=10, color=DARK, weight="bold")
    ax.set_xlabel("time (ms)", fontsize=9.5, color=SUB)
axes[0].set_ylabel("acceleration", fontsize=9.5, color=SUB)
fig.savefig("kurtosis-impacts.png", dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.08)
