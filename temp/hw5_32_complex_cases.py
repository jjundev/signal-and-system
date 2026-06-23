import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec

def X_triangle(Omega, B, peak=2.0):
    """2pi-periodic triangular DTFT spectrum (handles wrap-around automatically)."""
    Om = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Om) <= B, peak * (1.0 - np.abs(Om) / B), 0.0)

def Y_dtft(Omega, Omega0, B):
    return 0.5 * (X_triangle(Omega - Omega0, B) + X_triangle(Omega + Omega0, B))

pi = np.pi

fig = plt.figure(figsize=(16, 9.5))
gs = GridSpec(2, 5, figure=fig, height_ratios=[1, 1.15], hspace=0.5, wspace=0.32)

fig.suptitle(
    'Beyond the 4 textbook cases — the real shape morphs continuously with $\\Omega_0$',
    fontsize=15, fontweight='bold', y=0.97
)

# ---- Top row: morph sweep at FIXED B = pi/2, varying Omega0 ----
B = pi/2
sweep = [
    (pi/2,  r'$\Omega_0=B$',        'two triangles\njust touching\n(NOT aliased)', 'royalblue'),
    (3*pi/8,r'$\frac{B}{2}<\Omega_0<B$', 'CAMEL:\ntwo humps +\nlow plateau', 'darkorange'),
    (pi/4,  r'$\Omega_0=\frac{B}{2}$',   'clean trapezoid\nflat top = 1', 'crimson'),
    (pi/8,  r'$\Omega_0<\frac{B}{2}$',   'TALL trapezoid\nflat > 1 +\nkinked shoulders', 'darkviolet'),
    (0.001, r'$\Omega_0\to 0$',          'back to triangle\npeak = 2', 'seagreen'),
]

Om = np.linspace(-1.35*pi, 1.35*pi, 9000)
xt = [-pi, -pi/2, 0, pi/2, pi]
xl = [r'$-\pi$', r'$-\frac{\pi}{2}$', '0', r'$\frac{\pi}{2}$', r'$\pi$']

for k, (Om0, cond, desc, clr) in enumerate(sweep):
    ax = fig.add_subplot(gs[0, k])
    right = 0.5 * X_triangle(Om - Om0, B)
    left  = 0.5 * X_triangle(Om + Om0, B)
    Y = right + left
    ax.plot(Om, right, '--', color='gray', linewidth=0.9, alpha=0.7)
    ax.plot(Om, left,  '--', color='gray', linewidth=0.9, alpha=0.7)
    ax.fill_between(Om, 0, Y, where=(Y > 1e-6), color=clr, alpha=0.18)
    ax.plot(Om, Y, '-', color=clr, linewidth=2.6)

    ax.axhline(1.0, color='gray', linewidth=0.6, linestyle=':', alpha=0.5)
    ax.axhline(0, color='k', linewidth=0.5); ax.axvline(0, color='k', linewidth=0.5)
    ax.grid(alpha=0.18)
    ax.set_xlim(-1.35*pi, 1.35*pi); ax.set_ylim(-0.1, 2.15)
    ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=8)
    ax.set_yticks([0, 1, 2]); ax.tick_params(labelsize=8)
    ax.set_title(cond, fontsize=12, color=clr, fontweight='bold', pad=2)
    ax.text(0.5, 0.97, desc, transform=ax.transAxes, fontsize=8.3,
            ha='center', va='top', color=clr,
            bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=clr, alpha=0.85, lw=0.8))

fig.text(0.5, 0.515,
         r'Fixed $B=\pi/2$, sweeping $\Omega_0$ from $B$ down to $0$:'
         r'   separate  →  camel  →  trapezoid(=1)  →  tall trapezoid(>1)  →  triangle(=2)',
         ha='center', fontsize=11, style='italic', color='#444')

# ---- Bottom: DOUBLE aliasing (center AND edge overlap at once) ----
axd = fig.add_subplot(gs[1, :])
Om0, B = pi/2, 3*pi/4   # center overlap (pi/2 < 3pi/4) AND edge overlap (pi/2+3pi/4=5pi/4 > pi)
Omw = np.linspace(-2.15*pi, 2.15*pi, 18000)
right = 0.5 * X_triangle(Omw - Om0, B)
left  = 0.5 * X_triangle(Omw + Om0, B)
Y = right + left

axd.fill_between(Omw, 0, Y, where=(Y > 1e-6), color='crimson', alpha=0.10)
axd.plot(Omw, right, '--', color='seagreen', linewidth=1.3, alpha=0.8, label=r'$\frac{1}{2}X(\Omega-\Omega_0)$ (+ wraps)')
axd.plot(Omw, left,  '--', color='darkorange', linewidth=1.3, alpha=0.8, label=r'$\frac{1}{2}X(\Omega+\Omega_0)$ (+ wraps)')
axd.plot(Omw, Y, '-', color='crimson', linewidth=3.0, label=r'$Y(\Omega)$ = sum')

# mark both overlap zones
for c, txt in [(0, 'overlap\nat 0'), (pi, 'overlap\nat $+\\pi$'), (-pi, 'overlap\nat $-\\pi$')]:
    axd.axvline(c, color='purple', linewidth=0.8, linestyle='--', alpha=0.4)
axd.annotate('overlap at $\\Omega=0$', xy=(0, 0.7), xytext=(-1.7, 1.45),
             fontsize=10, color='purple', ha='center', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='purple', lw=1.2))
axd.annotate('AND overlap at $\\pm\\pi$\nsimultaneously', xy=(pi, 0.7), xytext=(pi+1.5, 1.5),
             fontsize=10, color='purple', ha='center', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='purple', lw=1.2))

axd.axhline(0, color='k', linewidth=0.5); axd.axvline(0, color='k', linewidth=0.5)
axd.grid(alpha=0.18)
axd.set_xlim(-2.15*pi, 2.15*pi); axd.set_ylim(-0.12, 1.75)
pit = [-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi]
pil = [r'$-2\pi$', r'$-\pi$', r'$-\frac{\pi}{2}$', '0', r'$\frac{\pi}{2}$', r'$\pi$', r'$2\pi$']
axd.set_xticks(pit); axd.set_xticklabels(pil, fontsize=9)
axd.set_xlabel(r'$\Omega$', fontsize=11); axd.set_ylabel(r'$Y(\Omega)$', fontsize=11)
axd.set_title(r'WORST CASE:  $\Omega_0=\pi/2,\ B=3\pi/4$  →  BOTH conditions fail '
              r'($\Omega_0<B$ AND $\Omega_0+B>\pi$)  →  double overlap, fully scrambled',
              fontsize=12, color='crimson', fontweight='bold', loc='left', pad=5)
axd.legend(loc='upper right', fontsize=9.5, framealpha=0.95, ncol=3)

plt.savefig(
    r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_complex_cases.png',
    dpi=120, bbox_inches='tight'
)
print("Saved: hw5_32_complex_cases.png")
