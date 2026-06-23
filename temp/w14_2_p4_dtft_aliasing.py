import matplotlib.pyplot as plt
import numpy as np

PI = np.pi
Om = np.linspace(-3 * PI, 3 * PI, 7000)

# ---- periodic rect input spectra (height 1, period 2pi) ----
def rect_per(Om, W):
    w = ((Om + PI) % (2 * PI)) - PI
    return np.where(np.abs(w) <= W, 1.0, 0.0)

# ---- DTFT{x^2} = (1/2pi)(X conv X) : periodic sum of linear-conv triangles ----
def tri_lin(Om, W):
    # linear self-convolution of unit-height rect (half-width W), times 1/2pi
    return np.maximum(0.0, 2 * W - np.abs(Om)) / (2 * PI)

def sq_per(Om, W, kmax=3):
    s = np.zeros_like(Om)
    for k in range(-kmax, kmax + 1):
        s += tri_lin(Om - 2 * PI * k, W)
    return s

cases = [
    ('X_1', PI / 4, r'$|\Omega|\leq\pi/4$', 0.45),
    ('X_2', PI / 2, r'$|\Omega|\leq\pi/2$', 0.70),
    ('X_3', 3 * PI / 4, r'$|\Omega|\leq3\pi/4$', 0.95),
]

xt = np.array([-3, -2, -1, 0, 1, 2, 3]) * PI
xl = [r'$-3\pi$', r'$-2\pi$', r'$-\pi$', '0', r'$\pi$', r'$2\pi$', r'$3\pi$']

def setup(ax, title, ylim):
    ax.axhline(0, color='k', linewidth=0.5)
    ax.axvline(0, color='k', linewidth=0.5)
    ax.axvline(PI, color='r', linestyle=':', linewidth=1.0, alpha=0.6)
    ax.axvline(-PI, color='r', linestyle=':', linewidth=1.0, alpha=0.6)
    ax.grid(alpha=0.3)
    ax.set_xlim(-3 * PI, 3 * PI)
    ax.set_ylim(*ylim)
    ax.set_xticks(xt); ax.set_xticklabels(xl)
    ax.set_xlabel(r'$\Omega$')
    ax.set_title(title, fontsize=12)

fig, axes = plt.subplots(3, 2, figsize=(14, 12))
fig.suptitle('Worksheet 14wk-2nd  [4] DTFT Properties (2) :  '
             r'$x_i^2[n]\ \leftrightarrow\ \frac{1}{2\pi}(X_i\circledast X_i)$',
             fontsize=15, fontweight='bold')

for row, (name, W, supp, ypk) in enumerate(cases):
    # left: input rect spectrum
    axL = axes[row, 0]
    axL.plot(Om, rect_per(Om, W), 'b-', linewidth=2.5)
    setup(axL, rf'${name}(\Omega)$ : rect, {supp}, height 1', (-0.3, 1.4))

    # right: squared spectrum
    axR = axes[row, 1]
    sq = sq_per(Om, W)
    alias = (2 * W) > PI + 1e-9
    if alias:
        # show individual replicas (dashed) to reveal overlap
        for k in (-1, 0, 1):
            axR.plot(Om, tri_lin(Om - 2 * PI * k, W),
                     color='gray', linestyle='--', linewidth=1.0, alpha=0.6)
        axR.plot(Om, sq, color='b', linewidth=2.6, label='aliased sum')
        axR.legend(fontsize=9, loc='upper right')
        tag = '  (ALIASING)'
        tagcol = 'red'
    else:
        axR.plot(Om, sq, color='b', linewidth=2.6)
        tag = '  (no aliasing)' if 2 * W < PI - 1e-9 else '  (borderline)'
        tagcol = 'green'
    setup(axR, rf'${name}^2(\Omega)$,  base half-width $={2*W/PI:.2f}\pi${tag}',
          (-0.15, ypk))
    axR.set_title(rf'${name}^2(\Omega)$,  base half-width $={2*W/PI:.2f}\pi$',
                  fontsize=12, color='k')
    axR.text(0.02, 0.88, tag.strip(), transform=axR.transAxes,
             color=tagcol, fontsize=11, fontweight='bold')
    # peak annotation
    axR.scatter([0], [W / PI], color='b', s=35, zorder=6)
    axR.text(0.25, W / PI + 0.03, f'peak={W/PI:.2f}', fontsize=9)

# X3^2 extra annotation: flat shoulder
axR3 = axes[2, 1]
axR3.annotate('flat shoulder = 1/2\n(should be 1/4)',
              xy=(PI * 0.85, 0.5), xytext=(PI * 1.3, 0.7),
              arrowprops=dict(arrowstyle='->', color='red', lw=1.5),
              color='red', fontsize=9)

plt.tight_layout(rect=[0, 0, 1, 0.97])
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\w14_2_p4_dtft_aliasing.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: w14_2_p4_dtft_aliasing.png")
