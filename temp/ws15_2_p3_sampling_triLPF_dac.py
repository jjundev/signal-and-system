import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

pi = np.pi
outdir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(outdir, exist_ok=True)

# --- digital-domain (panels 2,3) and analog-domain (panels 1,4) grids ---
W = np.linspace(-2.9 * pi, 2.9 * pi, 8000)
w_an = np.linspace(-30 * pi, 30 * pi, 8000)

def wrap(x):
    return ((x + pi) % (2 * pi)) - pi

def X_Om(x):                       # sampled spectrum: 2pi-periodic rect, height 40, |Om|<pi/2
    r = wrap(x)
    return np.where(np.abs(r) < pi / 2, 40.0, 0.0)

def H_Om(x):                       # triangular LPF: peak 1 at 0,+-2pi, base +-3pi/4
    r = wrap(x)
    return np.maximum(0.0, 1.0 - np.abs(r) / (3 * pi / 4))

def Y_Om(x):
    return X_Om(x) * H_Om(x)

X_w = np.where(np.abs(w_an) < 20 * pi, 1.0, 0.0)
Y_w = np.where(np.abs(w_an) < 20 * pi, 1.0 - np.abs(w_an) / (30 * pi), 0.0)

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle('Worksheet 15-2 [3]:  Sampling -> Triangular LPF -> DAC',
             fontsize=15, fontweight='bold')

# ---------- Panel 1: given X(omega) ----------
ax = axes[0, 0]
ax.fill_between(w_an, 0, X_w, color='b', alpha=0.25)
ax.plot(w_an, X_w, 'b-', lw=2.5)
ax.set_title(r'given: $X(\omega)$  (CT input, bandwidth 10 Hz)', fontsize=12)
ax.set_xlabel(r'$\omega$'); ax.set_ylabel('value')
ax.set_xlim(-30 * pi, 30 * pi); ax.set_ylim(-0.2, 1.35)
ax.set_xticks([-20 * pi, -10 * pi, 0, 10 * pi, 20 * pi])
ax.set_xticklabels([r'$-20\pi$', r'$-10\pi$', '0', r'$10\pi$', r'$20\pi$'])
ax.set_yticks([0, 1])
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5); ax.grid(alpha=0.3)
ax.text(0, 1.1, 'height 1', ha='center', fontsize=9, color='b')

# ---------- Panel 2: (a) X(Omega) with H(Omega) overlay ----------
ax = axes[0, 1]
ax.axvspan(-pi / 2, pi / 2, color='b', alpha=0.12)
ax.axvspan(-3 * pi / 4, -pi / 2, color='orange', alpha=0.10)
ax.axvspan(pi / 2, 3 * pi / 4, color='orange', alpha=0.10)
ax.fill_between(W, 0, X_Om(W), color='b', alpha=0.22)
l1, = ax.plot(W, X_Om(W), 'b-', lw=2, label=r'$X(\Omega)$ (height 40)')
ax.set_title(r'(a) $X(\Omega)$ [$f_s$=40]  &  $H(\Omega)$ triangular LPF', fontsize=12)
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$X(\Omega)$', color='b')
ax.set_xlim(-2.9 * pi, 2.9 * pi); ax.set_ylim(0, 46)
ax.set_yticks([0, 40 / 3, 40]); ax.set_yticklabels(['0', '40/3', '40'])
ax.tick_params(axis='y', labelcolor='b')
ax.set_xticks([-2 * pi, -pi, -pi / 2, 0, pi / 2, pi, 2 * pi])
ax.set_xticklabels([r'$-2\pi$', r'$-\pi$', r'$-\frac{\pi}{2}$', '0',
                    r'$\frac{\pi}{2}$', r'$\pi$', r'$2\pi$'])
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5); ax.grid(alpha=0.3)
axb = ax.twinx()
l2, = axb.plot(W, H_Om(W), color='darkorange', lw=2.5, label=r'$H(\Omega)$ (peak 1)')
axb.set_ylabel(r'$H(\Omega)$', color='darkorange'); axb.set_ylim(0, 1.3)
axb.set_yticks([0, 1 / 3, 1]); axb.set_yticklabels(['0', '1/3', '1'])
axb.tick_params(axis='y', labelcolor='darkorange')
for xv in [pi / 2, -pi / 2]:
    ax.plot([xv, xv], [0, 46], 'b--', lw=1, alpha=0.5)
for xv in [3 * pi / 4, -3 * pi / 4]:
    ax.plot([xv, xv], [0, 46], color='darkorange', ls='--', lw=1, alpha=0.5)
ax.legend(handles=[l1, l2], loc='upper right', fontsize=8)
ax.text(0, 43, r'signal band $|\Omega|<\frac{\pi}{2}$', ha='center', fontsize=8, color='b')

# ---------- Panel 3: (b) Y(Omega) ----------
ax = axes[1, 0]
ax.fill_between(W, 0, Y_Om(W), color='purple', alpha=0.3)
ax.plot(W, Y_Om(W), color='purple', lw=2.5)
ax.set_title(r'(b) $Y(\Omega)=H(\Omega)\,X(\Omega)$  (truncated triangle)', fontsize=12)
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Y(\Omega)$')
ax.set_xlim(-2.9 * pi, 2.9 * pi); ax.set_ylim(-2, 46)
ax.set_yticks([0, 40 / 3, 40]); ax.set_yticklabels(['0', '40/3', '40'])
ax.set_xticks([-2 * pi, -pi, -pi / 2, 0, pi / 2, pi, 2 * pi])
ax.set_xticklabels([r'$-2\pi$', r'$-\pi$', r'$-\frac{\pi}{2}$', '0',
                    r'$\frac{\pi}{2}$', r'$\pi$', r'$2\pi$'])
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5); ax.grid(alpha=0.3)
ax.scatter([0], [40], color='purple', s=40, zorder=5)
ax.scatter([pi / 2, -pi / 2], [40 / 3, 40 / 3], color='purple', s=40, zorder=5)
ax.annotate('40', xy=(0, 40), xytext=(0.3 * pi, 41), fontsize=9, color='purple')
ax.annotate('40/3', xy=(pi / 2, 40 / 3), xytext=(pi / 2 + 0.15 * pi, 40 / 3 + 3),
            fontsize=9, color='purple')

# ---------- Panel 4: (c) Y(omega) DAC output ----------
ax = axes[1, 1]
ax.fill_between(w_an, 0, Y_w, color='purple', alpha=0.3)
ax.plot(w_an, Y_w, color='purple', lw=2.5)
ax.set_title(r'(c) $Y(\omega)$  DAC output (CTFT, baseband)', fontsize=12)
ax.set_xlabel(r'$\omega$'); ax.set_ylabel(r'$Y(\omega)$')
ax.set_xlim(-30 * pi, 30 * pi); ax.set_ylim(-0.1, 1.2)
ax.set_yticks([0, 1 / 3, 1]); ax.set_yticklabels(['0', '1/3', '1'])
ax.set_xticks([-20 * pi, -10 * pi, 0, 10 * pi, 20 * pi])
ax.set_xticklabels([r'$-20\pi$', r'$-10\pi$', '0', r'$10\pi$', r'$20\pi$'])
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5); ax.grid(alpha=0.3)
ax.scatter([0], [1], color='purple', s=40, zorder=5)
ax.scatter([20 * pi, -20 * pi], [1 / 3, 1 / 3], color='purple', s=40, zorder=5)
ax.annotate('1', xy=(0, 1), xytext=(2 * pi, 1.03), fontsize=9, color='purple')
ax.annotate('1/3', xy=(20 * pi, 1 / 3), xytext=(20 * pi - 11 * pi, 1 / 3 + 0.07),
            fontsize=9, color='purple')

plt.tight_layout(rect=[0, 0, 1, 0.96])
fname = 'ws15_2_p3_sampling_triLPF_dac.png'
plt.savefig(os.path.join(outdir, fname), dpi=120, bbox_inches='tight')
print(f"Saved: {fname}")
