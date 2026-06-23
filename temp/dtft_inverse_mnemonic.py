import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi / 2

def sinc_safe(x):
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(x == 0, 1.0, np.sin(pi * x) / (pi * x))

n      = np.arange(-18, 19)
Omega  = np.linspace(-pi - 0.05, pi + 0.05, 2000)

rect_O  = np.where(np.abs(Omega) <= B, 1.0, 0.0)
tri_O   = np.maximum(0.0, 1.0 - np.abs(Omega) / B)
sinc_n  = sinc_safe(B * n / (2*pi))
sinc2_n = sinc_n ** 2

# normalise for display (peak = 1)
sinc_n  = sinc_n  / sinc_n[n == 0]
sinc2_n = sinc2_n / sinc2_n[n == 0]

C_r = 'steelblue'
C_t = 'crimson'

fig, axes = plt.subplots(2, 2, figsize=(11, 7))
fig.suptitle(
    'Mnemonic — Triangle DTFT  <=>  sinc^2\n'
    'Key idea: triangle = rect (*) rect   =>   IDTFT = sinc x sinc = sinc^2',
    fontsize=12, fontweight='bold')

xt = [-pi, -B, 0, B, pi]
xl = [r'$-\pi$', r'$-B$', r'$0$', r'$+B$', r'$+\pi$']

# ── (0,0) rect(Omega) ──────────────────────────────────────────────────
ax = axes[0, 0]
ax.fill_between(Omega, rect_O, alpha=0.2, color=C_r)
ax.plot(Omega, rect_O, color=C_r, lw=2.5)
ax.set_title(r'$\mathrm{rect}(\Omega/2B)$  [Freq domain]', fontsize=11, color=C_r)
ax.set_ylim(-0.25, 1.45); ax.set_ylabel('amplitude')
ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=9)
ax.set_xlim(-pi-0.1, pi+0.1)
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.grid(alpha=0.3); ax.set_xlabel(r'$\Omega$', fontsize=10)
ax.text(0.03, 0.92, 'Step 1: rect', transform=ax.transAxes,
        fontsize=9, color=C_r,
        bbox=dict(boxstyle='round', fc='white', ec=C_r, alpha=0.8))
ax.annotate('', xy=(1.08, 0.5), xytext=(0.98, 0.5),
            xycoords='axes fraction', textcoords='axes fraction',
            arrowprops=dict(arrowstyle='->', color='darkorange', lw=2.2))
ax.text(1.01, 0.57, r'$\otimes$', transform=ax.transAxes,
        fontsize=16, color='darkorange', ha='center')

# ── (0,1) triangle(Omega) ─────────────────────────────────────────────
ax = axes[0, 1]
ax.fill_between(Omega, tri_O, alpha=0.2, color=C_t)
ax.plot(Omega, tri_O, color=C_t, lw=2.5)
ax.set_title(r'$\Lambda(\Omega/B)$  triangle  [Freq domain]', fontsize=11, color=C_t)
ax.set_ylim(-0.25, 1.45); ax.set_ylabel('amplitude')
ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=9)
ax.set_xlim(-pi-0.1, pi+0.1)
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.grid(alpha=0.3); ax.set_xlabel(r'$\Omega$', fontsize=10)
ax.text(0.03, 0.92, r'rect $\otimes$ rect = triangle', transform=ax.transAxes,
        fontsize=9, color=C_t,
        bbox=dict(boxstyle='round', fc='white', ec=C_t, alpha=0.8))

# vertical IDTFT arrows (text only)
for col_idx, col, txt in [(0, C_r, 'IDTFT'), (1, C_t, 'IDTFT')]:
    axes[0, col_idx].text(0.5, -0.22, r'$\Downarrow$ IDTFT',
                          transform=axes[0, col_idx].transAxes,
                          ha='center', fontsize=11, color='gray', style='italic')

# ── (1,0) sinc[n] ─────────────────────────────────────────────────────
ax = axes[1, 0]
ml, sl, bl = ax.stem(n, sinc_n, linefmt=C_r, markerfmt='o', basefmt='k-')
plt.setp(sl, linewidth=1.3, color=C_r, alpha=0.7)
plt.setp(ml, markersize=5, color=C_r)
ax.set_title(r'$\mathrm{sinc}(Bn/2\pi)$  [Time domain]', fontsize=11, color=C_r)
ax.set_ylim(-0.45, 1.3); ax.set_ylabel('amplitude')
ax.set_xlim(-18, 18); ax.set_xlabel('n', fontsize=10)
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.grid(alpha=0.3)
ax.text(0.03, 0.92, 'Step 2: sinc', transform=ax.transAxes,
        fontsize=9, color=C_r,
        bbox=dict(boxstyle='round', fc='white', ec=C_r, alpha=0.8))
ax.annotate('', xy=(1.08, 0.5), xytext=(0.98, 0.5),
            xycoords='axes fraction', textcoords='axes fraction',
            arrowprops=dict(arrowstyle='->', color='darkorange', lw=2.2))
ax.text(1.01, 0.57, r'$\times$', transform=ax.transAxes,
        fontsize=18, color='darkorange', ha='center')

# ── (1,1) sinc^2[n] ───────────────────────────────────────────────────
ax = axes[1, 1]
ml, sl, bl = ax.stem(n, sinc2_n, linefmt=C_t, markerfmt='o', basefmt='k-')
plt.setp(sl, linewidth=1.3, color=C_t, alpha=0.7)
plt.setp(ml, markersize=5, color=C_t)
ax.set_title(r'$\mathrm{sinc}^2(Bn/2\pi)$  [Time domain]  = answer',
             fontsize=11, color=C_t)
ax.set_ylim(-0.15, 1.3); ax.set_ylabel('amplitude')
ax.set_xlim(-18, 18); ax.set_xlabel('n', fontsize=10)
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.grid(alpha=0.3)
ax.text(0.03, 0.92, r'sinc $\times$ sinc = sinc$^2$', transform=ax.transAxes,
        fontsize=9, color=C_t,
        bbox=dict(boxstyle='round', fc='white', ec=C_t, alpha=0.8))
ax.annotate(r'$x[0]=\frac{B}{\pi}$ (peak)', xy=(0, 1.0), xytext=(4, 0.75),
            fontsize=9, color=C_t,
            arrowprops=dict(arrowstyle='->', color=C_t, lw=1.2))

# ── Bottom summary box ────────────────────────────────────────────────
fig.text(0.5, 0.005,
         r'Amplitude: $x[n] = \frac{B}{\pi}\,\mathrm{sinc}^2\!\left(\frac{B}{2\pi}n\right)$'
         r'          Parameter: $B$ (half-bw in $\Omega$) $\rightarrow$ divide by $2\pi$ for sinc argument',
         ha='center', fontsize=10.5,
         bbox=dict(boxstyle='round', fc='lightyellow', ec='orange', alpha=0.9))

plt.tight_layout(rect=[0, 0.06, 1, 1])
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dtft_inverse_mnemonic.png',
            dpi=120, bbox_inches='tight')
print("Saved: dtft_inverse_mnemonic.png")
