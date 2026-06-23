import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

def draw_copies(ax, fs, height, krange):
    cols = ['#9ecae1', '#fdae6b']   # alternate light colors to show separate copies
    for k in krange:
        c = fs * k
        left = c - 20
        col = cols[k % 2]
        ax.add_patch(Rectangle((left, 0), 40, height,
                               facecolor=col, alpha=0.7, edgecolor='blue', lw=1.8))
        ax.axvline(c, color='gray', linestyle=':', linewidth=1.0, alpha=0.7)
        lbl = '0' if k == 0 else (f'{k}fs' if k != 1 and k != -1 else ('fs' if k == 1 else '-fs'))
        ax.text(c, -0.13*height, lbl, ha='center', va='top', fontsize=8, color='dimgray')

fig, axes = plt.subplots(2, 1, figsize=(10, 8))

# ===== (a) fs = 40 : copies TOUCH -> flat =====
ax = axes[0]
draw_copies(ax, 40, 40, range(-2, 3))
ax.plot([-110, 110], [40, 40], 'b--', linewidth=2.2, alpha=0.9)
ax.text(0, 44, 'sum = 40  (FLAT, no gap)', ha='center', fontsize=10,
        color='blue', fontweight='bold')
ax.set_title(r'(a) Sampling at $f_s$ = 40 Hz (= 2B): copies of X(f) TOUCH at f = $\pm$20  ->  fills everything',
             fontsize=11)
ax.set_xlabel('f  (Hz)')
ax.set_ylabel(r'$\tilde{X}(f)$')
ax.set_xlim(-110, 110)
ax.set_ylim(-8, 58)
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

# ===== (b) fs = 80 : copies SEPARATED -> gaps =====
ax = axes[1]
draw_copies(ax, 80, 80, range(-1, 2))
ax.set_title(r'(b) Sampling at $f_s$ = 80 Hz (> 2B): copies SEPARATED  ->  GAPS (zero) between them',
             fontsize=11)
ax.set_xlabel('f  (Hz)')
ax.set_ylabel(r'$\tilde{X}(f)$')
ax.set_xlim(-110, 110)
ax.set_ylim(-16, 100)
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
# mark gap
ax.annotate('GAP = 0', xy=(40, 3), xytext=(40, 45), ha='center', fontsize=10, color='red',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.4))
ax.annotate('', xy=(-40, 3), xytext=(-40, 40),
            arrowprops=dict(arrowstyle='->', color='red', lw=1.4))
ax.text(0, 84, 'each copy height 80', ha='center', fontsize=9, color='blue')

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\spectrum_replication_fs40_fs80.png',
            dpi=120, bbox_inches='tight')
print("Saved: spectrum_replication_fs40_fs80.png")
