import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

pi = np.pi
Omega = np.linspace(-2*pi, 2*pi, 4000)

def Z_a(Om):
    # B = pi/4, 2B = pi/2, no aliasing
    Om = np.mod(Om + pi, 2*pi) - pi  # fold to [-pi, pi]
    return np.where(np.abs(Om) <= pi/2, (pi/2 - np.abs(Om)) / (2*pi), 0.0)

def Z_b(Om):
    # B = pi/2, 2B = pi, no aliasing (boundary)
    Om = np.mod(Om + pi, 2*pi) - pi
    return np.where(np.abs(Om) <= pi, (pi - np.abs(Om)) / (2*pi), 0.0)

def Z_c_normal(Om):
    # B = 3pi/4, triangular part only (|Om| <= pi/2)
    Om = np.mod(Om + pi, 2*pi) - pi
    return np.where(np.abs(Om) <= pi/2, (3*pi/2 - np.abs(Om)) / (2*pi), np.nan)

def Z_c_aliased(Om):
    # B = 3pi/4, flat aliased part (pi/2 < |Om| <= pi)
    Om = np.mod(Om + pi, 2*pi) - pi
    return np.where((np.abs(Om) > pi/2) & (np.abs(Om) <= pi), 0.5, np.nan)

ticks_x = [-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi]
tick_labels = [r'$-2\pi$', r'$-\pi$', r'$-\pi/2$', '0',
               r'$\pi/2$', r'$\pi$', r'$2\pi$']

fig, axes = plt.subplots(1, 3, figsize=(16, 4))
fig.suptitle(r'HW5 [33]  $z[n]=x^2[n]$,  DTFT $Z(\Omega)$', fontsize=14, fontweight='bold')

# ── (a) ──────────────────────────────────────────────
ax = axes[0]
za = Z_a(Omega)
ax.plot(Omega, za, 'b-', linewidth=2.5)
ax.set_title(r'(a) $B=\pi/4$  [No aliasing]', fontsize=12)
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.05, 0.85)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
# key points
ax.scatter([0], [1/4], color='blue', s=60, zorder=5)
ax.annotate('1/4', xy=(0, 1/4), xytext=(0.3, 1/4+0.03), fontsize=9, color='blue')

# ── (b) ──────────────────────────────────────────────
ax = axes[1]
zb = Z_b(Omega)
ax.plot(Omega, zb, 'b-', linewidth=2.5)
ax.set_title(r'(b) $B=\pi/2$  [No aliasing]', fontsize=12)
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.05, 0.85)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.scatter([0], [1/2], color='blue', s=60, zorder=5)
ax.annotate('1/2', xy=(0, 1/2), xytext=(0.3, 1/2+0.03), fontsize=9, color='blue')

# ── (c) ──────────────────────────────────────────────
ax = axes[2]
zc_n = Z_c_normal(Omega)
zc_a = Z_c_aliased(Omega)
ax.plot(Omega, zc_n, 'b-', linewidth=2.5, label='triangular (normal)')
ax.plot(Omega, zc_a, 'r-', linewidth=2.5, label='flat (aliased)')
ax.set_title(r'(c) $B=3\pi/4$  [Aliased!]', fontsize=12)
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-2*pi, 2*pi); ax.set_ylim(-0.05, 0.85)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.scatter([0], [3/4], color='blue', s=60, zorder=5)
ax.annotate('3/4', xy=(0, 3/4), xytext=(0.3, 3/4+0.02), fontsize=9, color='blue')
ax.scatter([-pi/2, pi/2], [0.5, 0.5], color='red', s=60, zorder=5)
ax.annotate('1/2', xy=(pi/2, 0.5), xytext=(pi/2+0.15, 0.5+0.03), fontsize=9, color='red')
ax.legend(fontsize=8, loc='upper right')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_33_DTFT.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print(f"Saved: hw5_33_DTFT.png")
