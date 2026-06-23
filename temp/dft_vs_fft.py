import matplotlib.pyplot as plt

def ypos(r):
    return 7 - r

NODE_COLOR  = '#1f4e79'
LINE_COLOR  = '#9aa3ad'
CROSS_COLOR = '#c44'
DENSE_COLOR = '#3b6fa0'
TW0_COLOR   = '#9aa3ad'
TW_COLOR    = '#0a7d3c'

input_order = [0, 4, 2, 6, 1, 5, 3, 7]
stages = [
    [(0, 1, 0), (2, 3, 0), (4, 5, 0), (6, 7, 0)],
    [(0, 2, 0), (1, 3, 2), (4, 6, 0), (5, 7, 2)],
    [(0, 4, 0), (1, 5, 1), (2, 6, 2), (3, 7, 3)],
]

fig, (axL, axR) = plt.subplots(1, 2, figsize=(16, 7))

# ============ LEFT: direct DFT (fully connected, N^2 edges) ============
xin, xout = 0.0, 2.6
# all 64 edges
for i in range(8):
    for k in range(8):
        axL.plot([xin, xout], [ypos(i), ypos(k)],
                 color=DENSE_COLOR, lw=0.6, alpha=0.30, zorder=1)
for r in range(8):
    axL.scatter([xin], [ypos(r)], color=NODE_COLOR, s=42, zorder=5)
    axL.scatter([xout], [ypos(r)], color=NODE_COLOR, s=42, zorder=5)
    axL.text(xin - 0.18, ypos(r), r'$x[%d]$' % r, fontsize=11, ha='right', va='center')
    axL.text(xout + 0.18, ypos(r), r'$X[%d]$' % r, fontsize=11, ha='left',
             va='center', color=NODE_COLOR, fontweight='bold')

axL.set_title('Direct DFT\n'
              r'every $x[n]\to$ every $X[k]$   $\Rightarrow\ N^2 = 64$ multiplies',
              fontsize=13, pad=16, color='#a00')
axL.set_xlim(xin - 0.9, xout + 0.9)
axL.set_ylim(-0.8, 8.0)
axL.axis('off')

# ============ RIGHT: FFT butterfly (sparse, N/2*log2N edges) ============
xcol = [0, 2.0, 4.0, 6.0]
for s, pairs in enumerate(stages):
    a, b = xcol[s], xcol[s + 1]
    for (i, j, tw) in pairs:
        yi, yj = ypos(i), ypos(j)
        axR.plot([a, b], [yi, yi], color=LINE_COLOR, lw=1.2, zorder=2)
        axR.plot([a, b], [yj, yj], color=LINE_COLOR, lw=1.2, zorder=2)
        axR.plot([a, b], [yi, yj], color=CROSS_COLOR, lw=1.0, alpha=0.8, zorder=2)
        axR.plot([a, b], [yj, yi], color=CROSS_COLOR, lw=1.0, alpha=0.8, zorder=2)
        if tw != 0:
            axR.text(a + 0.42, yj - 0.30, r'$W_8^{%d}$' % tw, color=TW_COLOR,
                     fontsize=9, fontweight='bold', ha='left', va='top', zorder=6,
                     bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.75))
for x in xcol:
    for r in range(8):
        axR.scatter([x], [ypos(r)], color=NODE_COLOR, s=34, zorder=5)
for r in range(8):
    axR.text(xcol[0] - 0.30, ypos(r), r'$x[%d]$' % input_order[r],
             fontsize=10.5, ha='right', va='center')
    axR.text(xcol[-1] + 0.25, ypos(r), r'$X[%d]$' % r,
             fontsize=10.5, ha='left', va='center', color=NODE_COLOR, fontweight='bold')

axR.set_title('FFT (radix-2 DIT)\n'
              r'3 stages of butterflies   $\Rightarrow\ \frac{N}{2}\log_2 N = 12$ multiplies',
              fontsize=13, pad=16, color='#0a7d3c')
axR.set_xlim(xcol[0] - 1.0, xcol[-1] + 1.0)
axR.set_ylim(-0.8, 8.0)
axR.axis('off')

fig.suptitle(r'Direct DFT vs FFT  ($N=8$):  same output, $64 \to 12$ multiplies',
             fontsize=15, fontweight='bold', y=1.02)

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dft_vs_fft.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: dft_vs_fft.png")
