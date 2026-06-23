import matplotlib.pyplot as plt
import numpy as np

def X_triangle(Omega, B, peak=2.0):
    """2pi-periodic triangular DTFT spectrum, peak at multiples of 2pi."""
    Om = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Om) <= B, peak * (1.0 - np.abs(Om) / B), 0.0)

pi = np.pi
Om = np.linspace(-2.1 * pi, 2.1 * pi, 16000)

fig, axes = plt.subplots(2, 1, figsize=(13, 11),
                         gridspec_kw={'hspace': 0.42})

fig.suptitle(
    r'How $Y(\Omega)=\frac{1}{2}[\,X(\Omega-\Omega_0)+X(\Omega+\Omega_0)\,]$ overlaps  →  ALIASING',
    fontsize=14, fontweight='bold', y=0.97
)

pi_ticks = [-2*pi, -pi, -pi/2, -pi/4, 0, pi/4, pi/2, pi, 2*pi]
pi_labels = [r'$-2\pi$', r'$-\pi$', r'$-\frac{\pi}{2}$', r'$-\frac{\pi}{4}$',
             r'$0$', r'$\frac{\pi}{4}$', r'$\frac{\pi}{2}$', r'$\pi$', r'$2\pi$']

# ============ (a) Ω0 = π/8, B = π/4  — CENTER overlap ============
ax = axes[0]
Om0, B = pi/8, pi/4
right = 0.5 * X_triangle(Om - Om0, B)   # X(Ω−Ω0)/2  centered +Ω0
left  = 0.5 * X_triangle(Om + Om0, B)   # X(Ω+Ω0)/2  centered −Ω0
Y = right + left

# overlap shading near 0
ax.axvspan(-(B-Om0), (B-Om0), color='gold', alpha=0.18, zorder=0)

ax.plot(Om, right, '--', color='seagreen', linewidth=1.8,
        label=r'$\frac{1}{2}X(\Omega-\Omega_0)$  (shift +$\Omega_0$)')
ax.plot(Om, left, '--', color='darkorange', linewidth=1.8,
        label=r'$\frac{1}{2}X(\Omega+\Omega_0)$  (shift $-\Omega_0$)')
ax.plot(Om, Y, '-', color='crimson', linewidth=3.0, label=r'$Y(\Omega)$ = sum')
ax.fill_between(Om, 0, Y, where=(Y > 1e-6), color='crimson', alpha=0.08)

# annotate flat top
ax.annotate('flat top, height 1\n(= sum of two inner slopes)',
            xy=(0, 1.0), xytext=(0.9, 1.28),
            fontsize=10, color='crimson', ha='left',
            arrowprops=dict(arrowstyle='->', color='crimson', lw=1.3))
ax.annotate('OVERLAP\n(both copies > 0)\n→ ALIASED',
            xy=(0, 0.18), xytext=(-3.0, 0.85), fontsize=10, color='#9A6A00',
            ha='center', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='#9A6A00', lw=1.3))

ax.axhline(0, color='k', linewidth=0.6); ax.axvline(0, color='k', linewidth=0.6)
ax.axhline(1.0, color='crimson', linewidth=0.7, linestyle=':', alpha=0.5)
ax.grid(alpha=0.2)
ax.set_xlim(-2.1*pi, 2.1*pi); ax.set_ylim(-0.12, 1.55)
ax.set_xticks(pi_ticks); ax.set_xticklabels(pi_labels, fontsize=9)
ax.set_yticks([0, 0.5, 1.0]); ax.set_ylabel(r'$Y(\Omega)$', fontsize=11)
ax.set_title(r'(a)  $\Omega_0=\pi/8 < B=\pi/4$  →  centers too close, overlap at $\Omega=0$',
             fontsize=11.5, color='crimson', fontweight='bold', loc='left', pad=4)
ax.legend(loc='upper right', fontsize=9.5, framealpha=0.95)

# ============ (d) Ω0 = π, B = π/4  — EDGE overlap (full coincide) ============
ax = axes[1]
Om0, B = pi, pi/4
right = 0.5 * X_triangle(Om - Om0, B)
left  = 0.5 * X_triangle(Om + Om0, B)
Y = right + left

for c in [-pi, pi]:
    ax.axvspan(c - B, c + B, color='gold', alpha=0.18, zorder=0)

ax.plot(Om, right + 0.012, '--', color='seagreen', linewidth=1.8,
        label=r'$\frac{1}{2}X(\Omega-\pi)$')
ax.plot(Om, left - 0.012, '--', color='darkorange', linewidth=1.8,
        label=r'$\frac{1}{2}X(\Omega+\pi)$  (= same, $2\pi$-shift!)')
ax.plot(Om, Y, '-', color='crimson', linewidth=3.0, label=r'$Y(\Omega)$ = sum')
ax.fill_between(Om, 0, Y, where=(Y > 1e-6), color='crimson', alpha=0.08)

ax.annotate('two copies COINCIDE\n→ height doubles to 2\n(no 1/2 reduction)',
            xy=(pi, 1.95), xytext=(pi - 2.6, 1.45),
            fontsize=10, color='crimson', ha='center', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='crimson', lw=1.3))
ax.annotate(r'each dashed copy peak = 1',
            xy=(pi - B/2, 0.5), xytext=(0.2, 0.62), fontsize=9.5, color='seagreen',
            ha='center', arrowprops=dict(arrowstyle='->', color='seagreen', lw=1.1))

ax.axhline(0, color='k', linewidth=0.6); ax.axvline(0, color='k', linewidth=0.6)
ax.axhline(2.0, color='crimson', linewidth=0.7, linestyle=':', alpha=0.5)
ax.axhline(1.0, color='gray', linewidth=0.7, linestyle=':', alpha=0.4)
ax.grid(alpha=0.2)
ax.set_xlim(-2.1*pi, 2.1*pi); ax.set_ylim(-0.15, 2.5)
ax.set_xticks(pi_ticks); ax.set_xticklabels(pi_labels, fontsize=9)
ax.set_yticks([0, 1.0, 2.0]); ax.set_ylabel(r'$Y(\Omega)$', fontsize=11)
ax.set_xlabel(r'$\Omega$', fontsize=11)
ax.set_title(r'(d)  $\Omega_0=\pi,\ B=\pi/4$  →  copies land on same spot at $\pm\pi$  (edge overlap)',
             fontsize=11.5, color='crimson', fontweight='bold', loc='left', pad=4)
ax.legend(loc='upper right', fontsize=9.5, framealpha=0.95)

plt.savefig(
    r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_alias_decomposition.png',
    dpi=120, bbox_inches='tight'
)
print("Saved: hw5_32_alias_decomposition.png")
