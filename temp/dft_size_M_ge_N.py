import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# ---------------------------------------------------------------
# Why M >= N is always safe.
# An M-point DFT periodically extends x[n] with period M:
#       x_tilde[n] = sum_r x[n - r*M]
#   M = N : copies just touch        -> one period = [original]
#   M > N : copies separated by zeros-> one period = [original | zeros]  (zero-padding)
# In both cases the first N samples of any period == original  -> recoverable.
# Example: x[n] = [1,2,3,4], N = 4.   M = 4 vs M = 8.
# ---------------------------------------------------------------
out_dir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(out_dir, exist_ok=True)

x = np.array([1, 2, 3, 4])      # length N = 4
N = 4

def xval(n):
    return float(x[n]) if 0 <= n < N else 0.0

n_axis = np.arange(-2, 17)

fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
fig.suptitle(r'$M \geq N$ is always safe   ($x[n]=[1,2,3,4]$,  length $N=4$)',
             fontsize=13, fontweight='bold')

panels = [(axes[0], 4, (-0.5, 3.5), r'$M = 4 = N$ :  copies just touch  (no gap, no overlap)'),
          (axes[1], 8, (-0.5, 7.5), r'$M = 8 > N$ :  original  +  zeros  (zero-padding)')]

for ax, M, box, title in panels:
    orig_n, orig_v, pad_n = [], [], []
    for n in n_axis:
        idx = n % M
        if idx < N:
            orig_n.append(n)
            orig_v.append(xval(idx))
        else:
            pad_n.append(n)
    # original samples : blue stems
    ml, sl, bl = ax.stem(orig_n, orig_v, linefmt='b-', markerfmt='bo', basefmt=' ')
    plt.setp(sl, linewidth=2.0)
    plt.setp(ml, markersize=7, zorder=5)
    # padding zeros : open circles sitting at 0
    if pad_n:
        ax.scatter(pad_n, np.zeros(len(pad_n)), facecolors='white',
                   edgecolors='gray', s=55, zorder=4, linewidths=1.3)
    # one period highlight
    ax.axvspan(box[0], box[1], color='green', alpha=0.10)
    ax.text((box[0] + box[1]) / 2, 9.2, 'one period (length M)', ha='center',
            color='green', fontsize=10)

    ax.set_title(title, fontsize=11)
    ax.set_xlabel('n')
    ax.set_xlim(-2.5, 16.5)
    ax.set_ylim(-0.8, 10)
    ax.set_xticks(range(-2, 17))
    ax.axhline(0, color='k', linewidth=0.5)
    ax.axvline(0, color='k', linewidth=0.5)
    ax.grid(alpha=0.3)

axes[0].set_ylabel(r'periodic extension  $\tilde{x}[n]$')

# annotate the original values inside the first period (both panels)
for ax in axes:
    for i in range(N):
        ax.annotate(str(int(x[i])), xy=(i, x[i]), xytext=(i + 0.12, x[i] + 0.45),
                    color='navy', fontsize=10)

# label original vs zero regions on the M=8 panel
axes[1].annotate('original\n(N = 4)', xy=(1.5, 0), xytext=(1.5, 6.6),
                 ha='center', color='navy', fontsize=10)
axes[1].annotate('zeros\n(M - N = 4)', xy=(5.5, 0.0), xytext=(5.5, 2.6),
                 ha='center', color='gray', fontsize=10,
                 arrowprops=dict(arrowstyle='->', color='gray'))

# legend (proxies) on the right panel where both kinds appear
proxies = [Line2D([0], [0], color='b', marker='o', linestyle='-',
                  label='original samples'),
           Line2D([0], [0], color='gray', marker='o', linestyle='None',
                  markerfacecolor='white', label='zeros (padding)')]
axes[1].legend(handles=proxies, loc='upper right', fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.94])
fname = 'dft_size_M_ge_N.png'
plt.savefig(os.path.join(out_dir, fname), dpi=120, bbox_inches='tight')
print("Saved: " + fname)
