import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# ---------------------------------------------------------------
# An M-point DFT of a length-N signal x[n] is the DFS of the
# signal periodically extended with period M:
#       x_tilde[n] = sum_r x[n - r*M]
#   M >= N : copies do NOT overlap  -> one period == original  (recoverable)
#   M <  N : copies overlap (time-domain aliasing)             (NOT recoverable)
# Example: x[n] = [1,2,3,4], N = 4.   M = 4 vs M = 2.
# ---------------------------------------------------------------
out_dir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(out_dir, exist_ok=True)

x = np.array([1, 2, 3, 4])      # length N = 4
N = 4

def xval(n):
    return float(x[n]) if 0 <= n < N else 0.0

n_axis = np.arange(-4, 9)

def periodic_sum(M):
    return np.array([sum(xval(n - M * r) for r in range(-4, 5)) for n in n_axis])

fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
fig.suptitle(r'Time-domain view of an $M$-point DFT   ($x[n]=[1,2,3,4]$,  length $N=4$)',
             fontsize=13, fontweight='bold')

panels = [
    (axes[0], 4, 'b', (-0.5, 3.5), r'$M = 4 = N$ :  no overlap  $\rightarrow$  recoverable'),
    (axes[1], 2, 'r', (-0.5, 1.5), r'$M = 2 < N$ :  copies overlap  $\rightarrow$  aliased'),
]

for ax, M, sumcolor, box, title in panels:
    # faint individual copies: original shifted by multiples of M
    for r in range(-1, 3):
        ncopy = np.arange(0, N) + M * r
        ml, sl, bl = ax.stem(ncopy, x, linefmt='-', markerfmt='o', basefmt=' ')
        plt.setp(sl, color='gray', alpha=0.35, linewidth=1.2)
        plt.setp(ml, color='gray', alpha=0.45, markersize=5)
    # bold periodic sum = what the M-point DFT actually represents
    xt = periodic_sum(M)
    ml, sl, bl = ax.stem(n_axis, xt, linefmt=sumcolor + '-',
                         markerfmt=sumcolor + 'o', basefmt=' ')
    plt.setp(sl, linewidth=2.2)
    plt.setp(ml, markersize=8, zorder=6)
    # highlight one period
    ax.axvspan(box[0], box[1], color='green', alpha=0.10)
    ax.text((box[0] + box[1]) / 2, 9.1, 'one period', ha='center',
            color='green', fontsize=10)

    ax.set_title(title, fontsize=11)
    ax.set_xlabel('n')
    ax.set_xlim(-4.5, 8.5)
    ax.set_ylim(-0.5, 10)
    ax.set_xticks(range(-4, 9))
    ax.axhline(0, color='k', linewidth=0.5)
    ax.axvline(0, color='k', linewidth=0.5)
    ax.grid(alpha=0.3)

axes[0].set_ylabel(r'periodic extension  $\tilde{x}[n]$')

# annotate one-period values
for n_, v_ in zip(range(4), x):                 # left: original survives
    axes[0].annotate(str(v_), xy=(n_, v_), xytext=(n_ + 0.12, v_ + 0.45),
                     color='navy', fontsize=10)
for n_, v_ in [(0, 4), (1, 6)]:                 # right: aliased sums
    axes[1].annotate(str(v_), xy=(n_, v_), xytext=(n_ + 0.15, v_ + 0.45),
                     color='darkred', fontsize=11, fontweight='bold')

proxies = [Line2D([0], [0], color='gray', alpha=0.6, marker='o', linestyle='-',
                  label='shifted copies of x[n]'),
           Line2D([0], [0], color='b', marker='o', linestyle='-',
                  label=r'sum $\tilde{x}[n]$  (= DFT view)')]
axes[0].legend(handles=proxies, loc='upper right', fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.94])
fname = 'dft_size_aliasing.png'
plt.savefig(os.path.join(out_dir, fname), dpi=120, bbox_inches='tight')
print("Saved: " + fname)
