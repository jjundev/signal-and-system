import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi / 2  # representative example: B = pi/2 → Z(±B) = 1

Omega = np.linspace(-2*pi, 2*pi, 8000)

def fold(Om):
    return np.mod(Om + pi, 2*pi) - pi

def X_spec(Om):
    return np.where(np.abs(fold(Om)) <= B, 1.0, 0.0)

def Y_spec(Om):
    Om_f = fold(Om)
    return 2 * (pi - np.abs(Om_f)) / pi

def Z_spec(Om):
    Om_f = fold(Om)
    return np.where(np.abs(Om_f) <= B, 2*(pi - np.abs(Om_f)) / pi, 0.0)

X = X_spec(Omega)
Y = Y_spec(Omega)
Z = Z_spec(Omega)

ticks_x = [-2*pi, -pi, -B, 0, B, pi, 2*pi]
tick_labels = [r'$-2\pi$', r'$-\pi$', r'$-\pi/2$', '0',
               r'$\pi/2$', r'$\pi$', r'$2\pi$']

fig, axes = plt.subplots(3, 1, figsize=(12, 9))
fig.suptitle(r'HW5 [34]  $z[n] = x[n]*y[n]$,  DTFT $Z(\Omega) = X(\Omega) \cdot Y(\Omega)$'
             + r'     $(B = \pi/2)$', fontsize=13, fontweight='bold')

# ── X(Ω) ──────────────────────────────────────────────────────
ax = axes[0]
ax.plot(Omega, X, 'b-', linewidth=2.5)
ax.set_title(r'$X(\Omega)$  —  rect, height 1, band $\pm B$', fontsize=11)
ax.set_ylabel(r'$X(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.15, 1.4)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.set_yticks([0, 1]); ax.set_yticklabels(['0', '1'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
# mark ±B
for xb in [-B, B]:
    ax.axvline(xb, color='gray', linestyle='--', linewidth=1, alpha=0.6)

# ── Y(Ω) ──────────────────────────────────────────────────────
ax = axes[1]
ax.plot(Omega, Y, 'g-', linewidth=2.5)
ax.set_title(r'$Y(\Omega)$  —  triangle, height 2, period $2\pi$', fontsize=11)
ax.set_ylabel(r'$Y(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.15, 2.4)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['0', '1', '2'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
# Y at ±B
y_at_B = 2*(pi - B)/pi
for xb in [-B, B]:
    ax.axvline(xb, color='gray', linestyle='--', linewidth=1, alpha=0.6)
    ax.scatter([xb], [y_at_B], color='green', s=50, zorder=5)

# ── Z(Ω) ──────────────────────────────────────────────────────
ax = axes[2]
ax.plot(Omega, Z, 'r-', linewidth=2.5, label=r'$Z(\Omega)=X(\Omega)\cdot Y(\Omega)$')
ax.set_title(r'$Z(\Omega) = X(\Omega) \cdot Y(\Omega)$  —  truncated triangle', fontsize=11)
ax.set_xlabel(r'$\Omega$')
ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.15, 2.4)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['0', '1', '2'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

# key points
ax.scatter([0], [2], color='red', s=60, zorder=5)
ax.annotate('2', xy=(0, 2), xytext=(0.15, 2.05), fontsize=10, color='red')
for xb in [-B, B]:
    ax.scatter([xb], [y_at_B], color='red', s=60, zorder=5)
    ax.axvline(xb, color='gray', linestyle='--', linewidth=1, alpha=0.6)
ax.annotate(f'Z(±B) = {y_at_B:.2g}', xy=(B, y_at_B),
            xytext=(B + 0.2, y_at_B + 0.1), fontsize=9, color='red')

# annotate formula
ax.text(-2*pi + 0.1, 2.1,
        r'$Z(\Omega)=\frac{2(\pi-|\Omega|)}{\pi}$  for $|\Omega|\leq B$',
        fontsize=9, color='darkred')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_DTFT.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_DTFT.png")
