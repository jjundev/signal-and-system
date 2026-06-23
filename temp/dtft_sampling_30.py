import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

pi = np.pi

# --- Helper: triangle spectrum (periodic, period 2pi) ---
def triangle_dtft(Omega, peak, half_bw):
    """Periodic triangle DTFT: sum over k=-1,0,1 (3 periods visible in [-2pi,2pi])"""
    y = np.zeros_like(Omega)
    for k in [-2, -1, 0, 1, 2]:
        center = 2 * pi * k
        y += np.maximum(0, peak * (1 - np.abs(Omega - center) / half_bw))
    return y

Omega = np.linspace(-2*pi - 0.01, 2*pi + 0.01, 4000)

# x1: aliased -> flat at 40
y1 = np.full_like(Omega, 40.0)

# x2: triangle peak=80, half_bw=pi, touching at +-pi
y2 = triangle_dtft(Omega, 80, pi)

# x3: triangle peak=160, half_bw=pi/2, gaps between triangles
y3 = triangle_dtft(Omega, 160, pi/2)

# --- Plot ---
fig, axes = plt.subplots(3, 1, figsize=(10, 10))
fig.suptitle('DTFT Spectra: Sampling at Different Rates\n(Homework 5, Problem [30])',
             fontsize=14, fontweight='bold')

colors = ['crimson', 'steelblue', 'seagreen']
titles = [
    r'$x_1[n]$: $f_s = 20$ Hz  — Aliased (triangles fully overlap)',
    r'$x_2[n]$: $f_s = 40$ Hz  — Borderline (triangles just touch)',
    r'$x_3[n]$: $f_s = 80$ Hz  — No aliasing (gaps between triangles)',
]
ys = [y1, y2, y3]
ylims = [(-8, 55), (-10, 100), (-15, 190)]
yticks = [[0, 40], [0, 40, 80], [0, 80, 160]]

xtick_vals = [-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi]
xtick_labels = [r'$-2\pi$', r'$-\pi$', r'$-\pi/2$', r'$0$',
                r'$+\pi/2$', r'$+\pi$', r'$+2\pi$']

for i, ax in enumerate(axes):
    ax.plot(Omega, ys[i], color=colors[i], linewidth=2.5)
    ax.axhline(0, color='k', linewidth=0.8)
    ax.axvline(0, color='k', linewidth=0.5, linestyle='--', alpha=0.4)

    # mark key Omega positions
    for xv in [-2*pi, -pi, -pi/2, pi/2, pi, 2*pi]:
        ax.axvline(xv, color='gray', linewidth=0.5, linestyle=':', alpha=0.5)

    ax.set_title(titles[i], fontsize=12)
    ax.set_xlabel(r'$\Omega$', fontsize=11)
    ax.set_ylabel(r'$X(\Omega)$', fontsize=11)
    ax.set_xlim(-2*pi - 0.2, 2*pi + 0.2)
    ax.set_ylim(ylims[i])
    ax.set_xticks(xtick_vals)
    ax.set_xticklabels(xtick_labels, fontsize=10)
    ax.set_yticks(yticks[i])
    ax.grid(alpha=0.3)

    # Aliased annotation for x1
    if i == 0:
        ax.text(0, 44, 'Aliased!!!', color='red', fontsize=13,
                fontweight='bold', ha='center', va='bottom')
        # show flat line annotation
        ax.annotate('Flat spectrum = 40\n(triangles completely overlap)',
                    xy=(pi, 40), xytext=(pi*0.5, 30),
                    fontsize=9, color='crimson',
                    arrowprops=dict(arrowstyle='->', color='crimson', lw=1.2))

    # Borderline annotation for x2
    if i == 1:
        ax.annotate('Touching at $\\pm\\pi$\n(Nyquist exact)',
                    xy=(pi, 0), xytext=(pi*0.5, 35),
                    fontsize=9, color='steelblue',
                    arrowprops=dict(arrowstyle='->', color='steelblue', lw=1.2))

    # Gap annotation for x3
    if i == 2:
        ax.annotate('Gap: $\\pi/2 < |\\Omega| < 3\\pi/2$',
                    xy=(pi*0.75, 0), xytext=(pi*0.6, 60),
                    fontsize=9, color='seagreen',
                    arrowprops=dict(arrowstyle='->', color='seagreen', lw=1.2))

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dtft_sampling_30.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: dtft_sampling_30.png")
