import matplotlib.pyplot as plt

# ---- layout ----
xcol = [0, 3.2, 6.4, 9.6]          # x positions: input, after stage1, stage2, output
def ypos(r):                       # row 0 at top
    return 7 - r

input_order = [0, 4, 2, 6, 1, 5, 3, 7]   # bit-reversed input order (top->bottom)

# stage definitions: each butterfly = (i_top_row, j_bottom_row, twiddle_exponent)
stages = [
    # Stage 1 : 2-point DFTs  (span 1 row)
    [(0, 1, 0), (2, 3, 0), (4, 5, 0), (6, 7, 0)],
    # Stage 2 : combine to 4-point DFTs (span 2 rows)
    [(0, 2, 0), (1, 3, 2), (4, 6, 0), (5, 7, 2)],
    # Stage 3 : combine to 8-point DFT (span 4 rows)
    [(0, 4, 0), (1, 5, 1), (2, 6, 2), (3, 7, 3)],
]

NODE_COLOR  = '#1f4e79'
LINE_COLOR  = '#9aa3ad'
CROSS_COLOR = '#c44'        # diagonal (cross) edges
TW0_COLOR   = '#9aa3ad'     # trivial twiddle W^0 = 1 (de-emphasized)
TW_COLOR    = '#0a7d3c'     # non-trivial twiddles

fig, ax = plt.subplots(figsize=(13.5, 8))

# ---- edges per stage ----
for s, pairs in enumerate(stages):
    xin, xout = xcol[s], xcol[s + 1]
    for (i, j, tw) in pairs:
        yi, yj = ypos(i), ypos(j)
        # straight edges (top->top, bottom->bottom)
        ax.plot([xin, xout], [yi, yi], color=LINE_COLOR, lw=1.3, zorder=2)
        ax.plot([xin, xout], [yj, yj], color=LINE_COLOR, lw=1.3, zorder=2)
        # cross (diagonal) edges -> these make the "butterfly"
        ax.plot([xin, xout], [yi, yj], color=CROSS_COLOR, lw=1.1, alpha=0.8, zorder=2)
        ax.plot([xin, xout], [yj, yi], color=CROSS_COLOR, lw=1.1, alpha=0.8, zorder=2)
        # twiddle label on the lower (j) input edge
        col = TW0_COLOR if tw == 0 else TW_COLOR
        wgt = 'normal' if tw == 0 else 'bold'
        txt = r'$W_8^{%d}\!=\!1$' % tw if tw == 0 else r'$W_8^{%d}$' % tw
        ax.text(xin + 0.55, yj - 0.30, txt, color=col, fontsize=9.5,
                fontweight=wgt, ha='left', va='top', zorder=6,
                bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.75))

# ---- nodes ----
for x in xcol:
    for r in range(8):
        ax.scatter([x], [ypos(r)], color=NODE_COLOR, s=34, zorder=5)

# ---- input / output labels ----
for r in range(8):
    ax.text(xcol[0] - 0.55, ypos(r), r'$x[%d]$' % input_order[r],
            fontsize=12, ha='right', va='center')
    ax.text(xcol[-1] + 0.45, ypos(r), r'$X[%d]$' % r,
            fontsize=12, ha='left', va='center', color=NODE_COLOR, fontweight='bold')

# ---- stage headers ----
headers = ['Stage 1\n(2-pt DFT)', 'Stage 2\n(4-pt combine)', 'Stage 3\n(8-pt combine)']
for s, h in enumerate(headers):
    xmid = (xcol[s] + xcol[s + 1]) / 2
    ax.text(xmid, 7.85, h, fontsize=11.5, ha='center', va='bottom',
            fontweight='bold', color='#333')
    # light vertical separators between stages
    if s > 0:
        ax.axvline(xcol[s], color='#dddddd', lw=1, zorder=0)

ax.text(xcol[0] - 0.55, 7.95, 'bit-reversed\ninput', fontsize=9.5,
        ha='right', va='bottom', style='italic', color='#666')
ax.text(xcol[-1] + 0.45, 7.95, 'natural\norder', fontsize=9.5,
        ha='left', va='bottom', style='italic', color='#666')

ax.set_title(r'$N=8$ Radix-2 DIT FFT  —  Signal Flow Graph   '
             r'($\log_2 8 = 3$ stages,  $\frac{N}{2}\log_2 N = 12$ multiplies)',
             fontsize=13.5, pad=26)

ax.set_xlim(xcol[0] - 1.4, xcol[-1] + 1.4)
ax.set_ylim(-0.8, 8.6)
ax.axis('off')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\fft8_butterfly.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: fft8_butterfly.png")
