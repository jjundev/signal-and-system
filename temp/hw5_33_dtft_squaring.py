import matplotlib.pyplot as plt
import numpy as np

pi = np.pi

def tri_single(Omega, center, B):
    """Single triangle: peak 2B/(2pi)=B/pi at center, base [center-2B, center+2B]."""
    peak = B / pi
    d = np.abs(Omega - center)
    return np.where(d <= 2 * B, peak * (1.0 - d / (2 * B)), 0.0)

def Z_periodic(Omega, B):
    """Sum of 2pi-periodic triangle copies."""
    total = np.zeros_like(Omega)
    for k in range(-3, 4):
        total += tri_single(Omega, 2 * pi * k, B)
    return total

Omega = np.linspace(-2.6 * pi, 2.6 * pi, 20000)

cases = [
    ('(a)', r'$B=\pi/4$', pi/4, False),
    ('(b)', r'$B=\pi/2$', pi/2, False),
    ('(c)', r'$B=3\pi/4$', 3*pi/4, True),
]

fig, axes = plt.subplots(4, 1, figsize=(13, 19),
                         gridspec_kw={'height_ratios': [1, 1, 1, 0.85], 'hspace': 0.55})

fig.suptitle(
    r'[33]  $z[n]=x^2[n]$  $\Rightarrow$  '
    r'$Z(\Omega)=\frac{1}{2\pi}\int_{-\pi}^{\pi}X(v)X(\Omega-v)\,dv$  '
    r'(rect $\circledast$ rect = triangle)' + '\n' +
    r'$X(\Omega)$: rect, height $=1$, $[-B,+B]$, $2\pi$-periodic    '
    r'$\Rightarrow$    $Z(\Omega)$: triangle, peak $=B/\pi$, base $\pm 2B$',
    fontsize=12.5, fontweight='bold', y=0.998
)

pi_ticks = [-5*pi/2, -2*pi, -3*pi/2, -pi, -pi/2, 0, pi/2, pi, 3*pi/2, 2*pi, 5*pi/2]
pi_labels = [
    r'$-\frac{5\pi}{2}$', r'$-2\pi$', r'$-\frac{3\pi}{2}$', r'$-\pi$', r'$-\frac{\pi}{2}$',
    r'$0$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$', r'$\frac{5\pi}{2}$'
]

for i, (label, params_str, B, aliased) in enumerate(cases):
    ax = axes[i]
    peak = B / pi
    Z = Z_periodic(Omega, B)
    ymax = peak * 1.45

    if aliased:
        # individual copies in black, summed result in thick red
        for k in range(-3, 4):
            single = tri_single(Omega, 2 * pi * k, B)
            ax.plot(Omega, single, color='k', linewidth=1.3, alpha=0.6,
                    label='individual copies' if k == 0 else None)
        ax.fill_between(Omega, 0, Z, where=(Z > 1e-8), alpha=0.12, color='crimson')
        ax.plot(Omega, Z, color='crimson', linewidth=2.8, label='summed (aliased)')
        ax.axhline(peak / 2, color='crimson', linewidth=1.0, linestyle=':', alpha=0.6)
        ax.legend(loc='upper right', fontsize=9, framealpha=0.9)
        # mark the valley fill level
        ax.annotate(f'valley = {peak/2:.2f}', xy=(pi, peak/2),
                    xytext=(pi + 0.25, peak * 0.72), fontsize=9, color='crimson',
                    arrowprops=dict(arrowstyle='->', color='crimson', lw=1.2))
    else:
        clr = 'royalblue'
        ax.fill_between(Omega, 0, Z, where=(Z > 1e-8), alpha=0.13, color=clr)
        ax.plot(Omega, Z, color=clr, linewidth=2.6)
        ax.axhline(peak, color=clr, linewidth=0.8, linestyle=':', alpha=0.5)

    ax.axhline(0, color='k', linewidth=0.6)
    ax.axvline(0, color='k', linewidth=0.6)
    for v in [-2*pi, -pi, pi, 2*pi]:
        ax.axvline(v, color='gray', linewidth=0.7, linestyle='--', alpha=0.3)

    ax.grid(alpha=0.2)
    ax.set_xlim(-2.6*pi, 2.6*pi)
    ax.set_ylim(-0.04 * (1 if peak < 1 else peak), ymax)
    ax.set_xticks(pi_ticks)
    ax.set_xticklabels(pi_labels, fontsize=9)

    peak_lbl = {pi/4: '1/4', pi/2: '1/2', 3*pi/4: '3/4'}[B]
    ax.set_yticks([0, peak])
    ax.set_yticklabels([r'$0$', f'${peak_lbl}$'], fontsize=10)
    ax.set_ylabel(r'$Z(\Omega)$', fontsize=11)
    if i == 2:
        ax.set_xlabel(r'$\Omega$', fontsize=11)

    alias_str = '  <-- ALIASED!!!' if aliased else '  <-- Not aliased'
    if B == pi/2:
        alias_str = '  <-- Not aliased (boundary touch)'
    title_clr = 'crimson' if aliased else 'steelblue'
    base_lbl = {pi/4: r'\pm\pi/2', pi/2: r'\pm\pi', 3*pi/4: r'\pm 3\pi/2'}[B]
    ax.set_title(f'{label}  {params_str}:   peak ${peak_lbl}$,  base ${base_lbl}${alias_str}',
                 fontsize=11, color=title_clr, fontweight='bold', loc='left', pad=3)

# --- Panel (d): conditions ---
ax_d = axes[3]
ax_d.axis('off')
cond_text = (
    "(d)  Why aliasing happens & how to avoid it\n\n"
    + r"Time-domain squaring  $\Rightarrow$  frequency-domain convolution" + "\n"
    + r"$\Rightarrow$  bandwidth doubles:   $X(\Omega)$ width $B$   $\rightarrow$   $Z(\Omega)$ width $2B$" + "\n\n"
    + "Case check:\n"
    + r"  (a) $B=\pi/4$:  $Z$ base $\pm\pi/2 < \pi$         $\rightarrow$  separated  $\rightarrow$  OK" + "\n"
    + r"  (b) $B=\pi/2$:  $Z$ base $\pm\pi$ (touch at $\pm\pi$) $\rightarrow$  boundary  $\rightarrow$  OK" + "\n"
    + r"  (c) $B=3\pi/4$: $Z$ base $\pm 3\pi/2 > \pi$        $\rightarrow$  overlap   $\rightarrow$  ALIASED" + "\n\n"
    + r"To avoid aliasing after multiplication:   $f_s \geq 4B$"
)
ax_d.text(0.5, 0.5, cond_text, ha='center', va='center', fontsize=12.5,
          transform=ax_d.transAxes,
          bbox=dict(boxstyle='round,pad=1.0', facecolor='#FFFFF0',
                    edgecolor='#B8A000', linewidth=2.0))
ax_d.set_title('(d)  Aliasing-free condition', fontsize=11, color='darkgreen',
               fontweight='bold', loc='left', pad=4)

plt.savefig(
    r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_33_dtft_squaring.png',
    dpi=120, bbox_inches='tight'
)
print("Saved: hw5_33_dtft_squaring.png")
