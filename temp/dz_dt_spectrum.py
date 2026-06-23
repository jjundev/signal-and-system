import matplotlib.pyplot as plt
import numpy as np

# Z(f): triangular pulse, peak=1 at f=0, zero at f=±20
# W(f) = j 2π f · Z(f)
# |W(f)| = 2π|f|(1 - |f|/20),  |f| ≤ 20
# ∠W(f) = +π/2 for 0<f<20, -π/2 for -20<f<0

f = np.linspace(-25, 25, 2000)
Z = np.where(np.abs(f) <= 20, 1 - np.abs(f) / 20, 0.0)
W_mag = 2 * np.pi * np.abs(f) * np.where(np.abs(f) <= 20, 1 - np.abs(f) / 20, 0.0)

# Phase: piecewise
phase = np.zeros_like(f)
phase[(f > 0) & (f < 20)] = np.pi / 2
phase[(f < 0) & (f > -20)] = -np.pi / 2
# Outside |f|>=20, phase is undefined (set to 0 but we will not draw there)

fig, axes = plt.subplots(2, 1, figsize=(8, 8))

# ---- Magnitude spectrum ----
ax = axes[0]
ax.plot(f, W_mag, 'b-', linewidth=2.5)

# Mark peaks at f = ±10
peak_val = 10 * np.pi
ax.scatter([-10, 10], [peak_val, peak_val], color='blue', s=60, zorder=5)
ax.plot([10, 10], [0, peak_val], 'b--', linewidth=1.5, alpha=0.5)
ax.plot([-10, -10], [0, peak_val], 'b--', linewidth=1.5, alpha=0.5)
ax.annotate(r'$10\pi$', xy=(10, peak_val), xytext=(11.5, peak_val),
            fontsize=12, color='blue', va='center')
ax.annotate(r'$10\pi$', xy=(-10, peak_val), xytext=(-18, peak_val),
            fontsize=12, color='blue', va='center')

ax.set_title(r'Magnitude Spectrum: $|W(f)| = 2\pi |f|(1 - |f|/20)$', fontsize=13)
ax.set_xlabel('f')
ax.set_ylabel(r'$|W(f)|$')
ax.set_xlim(-25, 25)
ax.set_ylim(-2, 38)
ax.set_xticks([-20, -10, 0, 10, 20])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

# ---- Phase spectrum ----
ax = axes[1]
# Right side: f in (0, 20) → +π/2
ax.plot([0.001, 20], [np.pi / 2, np.pi / 2], 'r-', linewidth=2.5)
# Left side: f in (-20, 0) → -π/2
ax.plot([-20, -0.001], [-np.pi / 2, -np.pi / 2], 'r-', linewidth=2.5)

# Open circles at boundaries (undefined points)
ax.scatter([0], [np.pi / 2], facecolors='white', edgecolors='red', s=60, zorder=5)
ax.scatter([0], [-np.pi / 2], facecolors='white', edgecolors='red', s=60, zorder=5)
ax.scatter([20], [np.pi / 2], facecolors='white', edgecolors='red', s=60, zorder=5)
ax.scatter([-20], [-np.pi / 2], facecolors='white', edgecolors='red', s=60, zorder=5)

# Vertical dashed lines at jumps
ax.plot([0, 0], [-np.pi / 2, np.pi / 2], 'r--', linewidth=1.5, alpha=0.5)

ax.set_title(r'Phase Spectrum: $\angle W(f)$', fontsize=13)
ax.set_xlabel('f')
ax.set_ylabel(r'$\angle W(f)$ [rad]')
ax.set_xlim(-25, 25)
ax.set_ylim(-np.pi, np.pi)
ax.set_xticks([-20, -10, 0, 10, 20])
ax.set_yticks([-np.pi / 2, 0, np.pi / 2])
ax.set_yticklabels([r'$-\pi/2$', '0', r'$+\pi/2$'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dz_dt_spectrum.png',
            dpi=120, bbox_inches='tight')
print("Saved: dz_dt_spectrum.png")
