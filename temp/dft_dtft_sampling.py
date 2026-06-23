import os
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------
# Signal x[n] = [1, 1, 0, 0]
#   DTFT : X(e^jw) = sum_n x[n] e^{-jwn} = 1 + e^{-jw}
#   |X(e^jw)| = |1 + e^{-jw}| = 2|cos(w/2)|
#   DFT  : X[k] = X(e^jw) sampled at w_k = 2*pi*k/N
#          (zero-padding the signal does NOT change the DTFT,
#           it only adds more sample points on the same curve)
# ---------------------------------------------------------------
out_dir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(out_dir, exist_ok=True)

w = np.linspace(0, 2 * np.pi, 1000)
mag_dtft = np.abs(1 + np.exp(-1j * w))

fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
fig.suptitle('DFT = sampling the DTFT spectrum at N equally-spaced points',
             fontsize=14, fontweight='bold')

configs = [(axes[0], 4, 'N = 4   DFT'),
           (axes[1], 8, 'N = 8   DFT  (zero-padded)')]

for ax, N, title in configs:
    # continuous DTFT curve
    ax.plot(w, mag_dtft, color='b', linewidth=2.5,
            label=r'DTFT $|X(e^{j\omega})|$  (continuous)', zorder=2)

    # DFT samples at w_k = 2*pi*k/N
    k = np.arange(N)
    wk = 2 * np.pi * k / N
    mag_k = np.abs(1 + np.exp(-1j * wk))
    markerline, stemlines, baseline = ax.stem(
        wk, mag_k, linefmt='r-', markerfmt='ro', basefmt=' ')
    plt.setp(stemlines, linewidth=1.5)
    plt.setp(markerline, markersize=7, zorder=5)
    markerline.set_label(r'DFT samples $|X[k]|$  (%d pts)' % N)

    ax.set_title(title, fontsize=13)
    ax.set_xlabel(r'$\omega$', fontsize=12)
    ax.set_xlim(-0.2, 2 * np.pi + 0.2)
    ax.set_ylim(-0.2, 2.5)
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels(['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    ax.axhline(0, color='k', linewidth=0.5)
    ax.axvline(0, color='k', linewidth=0.5)
    ax.grid(alpha=0.3)
    ax.legend(loc='upper center', fontsize=9)

axes[0].set_ylabel(r'magnitude  $|X|$', fontsize=12)

# annotate the N=4 sample values (the worked example)
labels = {0: '2', 1: r'$\sqrt{2}$', 2: '0', 3: r'$\sqrt{2}$'}
k4 = np.arange(4)
wk4 = 2 * np.pi * k4 / 4
mag4 = np.abs(1 + np.exp(-1j * wk4))
offsets = {0: (0.10, 0.10), 1: (0.12, 0.12), 2: (0.12, 0.12), 3: (-0.95, 0.12)}
for kk, ww, mm in zip(k4, wk4, mag4):
    dx, dy = offsets[kk]
    axes[0].annotate('X[%d]=%s' % (kk, labels[kk]), xy=(ww, mm),
                     xytext=(ww + dx, mm + dy), fontsize=10, color='darkred')

plt.tight_layout(rect=[0, 0, 1, 0.95])
filename = 'dft_dtft_sampling.png'
plt.savefig(os.path.join(out_dir, filename), dpi=120, bbox_inches='tight')
print("Saved: " + filename)
