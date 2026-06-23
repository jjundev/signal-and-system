import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

pi = np.pi
N = 8
outdir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(outdir, exist_ok=True)

n = np.arange(N)
v = np.exp(1j * 2 * pi / N * n)          # m=1 phasors: angles 0,45,...,315 deg
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

def arrow(ax, p0, p1, color, lw=2.2, alpha=1.0):
    ax.annotate('', xy=(p1.real, p1.imag), xytext=(p0.real, p0.imag),
                arrowprops=dict(arrowstyle='-|>', color=color, lw=lw,
                                alpha=alpha, shrinkA=0, shrinkB=0))

fig, axes = plt.subplots(1, 3, figsize=(16, 5.5))

# ---------- Panel 1: phasors from origin (m=1) ----------
ax = axes[0]
th = np.linspace(0, 2 * pi, 400)
ax.plot(np.cos(th), np.sin(th), 'k--', lw=1, alpha=0.35)
for k in range(N):
    c = colors[k % 4]                    # antipodal pair (k, k+4) shares color
    arrow(ax, 0 + 0j, v[k], c)
    ax.text(1.2 * v[k].real, 1.2 * v[k].imag, f'n={k}', ha='center',
            va='center', fontsize=8, color=c)
ax.scatter([0], [0], color='k', s=30, zorder=6)
ax.text(0, -1.62, r'$\sum_{n=0}^{7} e^{j(2\pi/8)n} = 0$', ha='center', fontsize=12)
ax.set_title('(1) m=1: 8 phasors from origin\n(8th roots of unity; antipodal pairs cancel)',
             fontsize=11)
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.78, 1.5); ax.set_aspect('equal')
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.grid(alpha=0.25); ax.set_xlabel('Re'); ax.set_ylabel('Im')

# ---------- Panel 2: tip-to-tail (m=1) closes ----------
ax = axes[1]
P = np.concatenate([[0 + 0j], np.cumsum(v)])     # P[8] = 0 (closes)
for k in range(N):
    arrow(ax, P[k], P[k + 1], colors[k % 4])
ax.scatter([0], [0], color='k', s=70, zorder=6)
ax.text(0.05, -0.30, 'start = end\n(Σ = 0)', ha='center', fontsize=9)
pad = 0.4
ax.set_xlim(P.real.min() - pad, P.real.max() + pad)
ax.set_ylim(P.imag.min() - pad - 0.25, P.imag.max() + pad)
ax.set_aspect('equal')
ax.set_title('(2) m=1: tip-to-tail closes\n(regular octagon returns to origin)', fontsize=11)
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.grid(alpha=0.25); ax.set_xlabel('Re'); ax.set_ylabel('Im')

# ---------- Panel 3: m=0, all aligned -> sum = N ----------
ax = axes[2]
v0 = np.ones(N, dtype=complex)                   # all phasors = 1 (angle 0)
P0 = np.concatenate([[0 + 0j], np.cumsum(v0)])   # 0,1,2,...,8
for k in range(N):
    arrow(ax, P0[k], P0[k + 1], colors[k % 4])
ax.scatter(range(N + 1), [0] * (N + 1), color='k', s=18, zorder=5)
ax.annotate('', xy=(8, -0.6), xytext=(0, -0.6),
            arrowprops=dict(arrowstyle='-|>', color='purple', lw=2.5))
ax.text(4, -0.98, r'resultant  $\sum = N = 8$', ha='center', fontsize=11, color='purple')
ax.set_title('(3) m=0: all phasors = 1 (aligned)\ntip-to-tail -> straight line, Σ = 8',
             fontsize=11)
ax.set_xlim(-0.6, 8.6); ax.set_ylim(-1.6, 1.2); ax.set_aspect('equal')
ax.axhline(0, color='gray', lw=0.5); ax.grid(alpha=0.25)
ax.set_xlabel('Re'); ax.set_ylabel('Im')

fig.suptitle(r'DFT Orthogonality:  $\sum_{n=0}^{N-1} e^{j(2\pi/N)mn} = 0$  (m not a multiple of N),'
             r'   $= N$  (m a multiple of N)    [N = 8]',
             fontsize=13, fontweight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.92])
fname = 'dft_orthogonality_phasor_sum.png'
plt.savefig(os.path.join(outdir, fname), dpi=120, bbox_inches='tight')
print(f"Saved: {fname}")
