import matplotlib.pyplot as plt
import numpy as np

def X_triangle(Omega, B, peak=2.0):
    """2pi-periodic triangular DTFT spectrum centered at multiples of 2pi."""
    Omega_mod = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Omega_mod) <= B, peak * (1.0 - np.abs(Omega_mod) / B), 0.0)

def Y_dtft(Omega, Omega0, B):
    return 0.5 * (X_triangle(Omega - Omega0, B) + X_triangle(Omega + Omega0, B))

pi = np.pi
Omega = np.linspace(-2.1 * pi, 2.1 * pi, 14000)

cases = [
    ('(a)', r'$\Omega_0=\pi/8,\ B=\pi/4$', pi/8, pi/4, True),
    ('(b)', r'$\Omega_0=\pi/4,\ B=\pi/4$', pi/4, pi/4, False),
    ('(c)', r'$\Omega_0=3\pi/4,\ B=\pi/4$', 3*pi/4, pi/4, False),
    ('(d)', r'$\Omega_0=\pi,\ B=\pi/4$', pi, pi/4, True),
]

fig, axes = plt.subplots(5, 1, figsize=(13, 23),
                         gridspec_kw={'height_ratios': [1, 1, 1, 1, 1.25], 'hspace': 0.58})

fig.suptitle(
    r'[32]  $y[n]=x[n]\cos(\Omega_0 n)$  $\Rightarrow$  '
    r'$Y(\Omega)=\frac{1}{2}[X(\Omega-\Omega_0)+X(\Omega+\Omega_0)]$' +
    '\n' +
    r'$X(\Omega)$: triangular, peak $=2$, zeros at $\pm B$, $2\pi$-periodic',
    fontsize=13, fontweight='bold', y=0.998
)

pi_ticks = [-2*pi, -3*pi/2, -pi, -pi/2, 0, pi/2, pi, 3*pi/2, 2*pi]
pi_labels = [
    r'$-2\pi$', r'$-\frac{3\pi}{2}$', r'$-\pi$', r'$-\frac{\pi}{2}$',
    r'$0$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'
]

for i, (label, params_str, Omega0, B, aliased) in enumerate(cases):
    ax = axes[i]
    Y = Y_dtft(Omega, Omega0, B)
    peak_val = float(np.max(Y))
    ymax = 1.55 if peak_val < 1.5 else 2.6

    clr = 'crimson' if aliased else 'royalblue'
    ax.fill_between(Omega, 0, Y, where=(Y > 1e-8), alpha=0.13, color=clr)
    ax.plot(Omega, Y, color=clr, linewidth=2.5)

    ax.axhline(0, color='k', linewidth=0.6)
    ax.axvline(0, color='k', linewidth=0.6)
    for v in [-2*pi, -pi, pi, 2*pi]:
        ax.axvline(v, color='gray', linewidth=0.7, linestyle='--', alpha=0.3)

    ax.grid(alpha=0.2)
    ax.set_xlim(-2.1*pi, 2.1*pi)
    ax.set_ylim(-0.12, ymax)
    ax.set_xticks(pi_ticks)
    ax.set_xticklabels(pi_labels, fontsize=9)

    peak_label = f'{peak_val:.0f}' if abs(peak_val - round(peak_val)) < 0.02 else f'{peak_val:.2f}'
    ax.set_yticks([0, peak_val])
    ax.set_yticklabels([r'$0$', f'${peak_label}$'], fontsize=10)
    ax.set_ylabel(r'$Y(\Omega)$', fontsize=11)
    if i == 3:
        ax.set_xlabel(r'$\Omega$', fontsize=11)

    alias_str = '  ← ALIASED!!!' if aliased else '  ← Not aliased'
    title_clr = 'crimson' if aliased else 'steelblue'
    ax.set_title(f'{label}  {params_str}{alias_str}',
                 fontsize=11, color=title_clr, fontweight='bold', loc='left', pad=3)

    # Horizontal dotted peak line
    ax.axhline(peak_val, color=clr, linewidth=0.8, linestyle=':', alpha=0.55)

# --- Panel (e): conditions ---
ax_e = axes[4]
ax_e.axis('off')
cond_text = (
    "(e)  No-aliasing conditions (both must hold simultaneously):\n\n"
    + r"   ①  $\Omega_0 \geq B$" + "\n"
    + r"   ②  $\Omega_0 + B \leq \pi$" + "\n\n"
    + "Case check  ($B = \\pi/4$  for all):\n\n"
    + r"  (a)  $\Omega_0=\pi/8 < B=\pi/4$                      →  fails ①  →  ALIASED" + "\n"
    + r"  (b)  $\Omega_0=\pi/4=B$,  $\Omega_0+B=\pi/2\leq\pi$  →  OK" + "\n"
    + r"  (c)  $\Omega_0=3\pi/4>B$, $\Omega_0+B=\pi\leq\pi$    →  OK" + "\n"
    + r"  (d)  $\Omega_0+B=5\pi/4>\pi$                         →  fails ②  →  ALIASED"
)
ax_e.text(0.5, 0.5, cond_text, ha='center', va='center', fontsize=12.5,
          transform=ax_e.transAxes,
          bbox=dict(boxstyle='round,pad=1.0', facecolor='#FFFFF0',
                    edgecolor='#B8A000', linewidth=2.0))
ax_e.set_title('(e)  Aliasing-free conditions', fontsize=11, color='darkgreen',
               fontweight='bold', loc='left', pad=4)

plt.savefig(
    r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_dtft_modulation.png',
    dpi=120, bbox_inches='tight'
)
print("Saved: hw5_32_dtft_modulation.png")
