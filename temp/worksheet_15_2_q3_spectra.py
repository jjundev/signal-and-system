import os
import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
outdir = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp'
os.makedirs(outdir, exist_ok=True)

# ---------- Panel 1: X(omega) original CT spectrum ----------
w = np.linspace(-30 * pi, 30 * pi, 6000)
Xw = np.where(np.abs(w) <= 20 * pi, 1.0, 0.0)

# ---------- Panel 2 & 3: digital frequency axis ----------
Om = np.linspace(-2.7 * pi, 2.7 * pi, 8000)
# X(Omega): 2pi-periodic rect, height 1/T = 40, support |Om|<pi/2 per period
phi = ((Om + pi) % (2 * pi)) - pi          # reduce to (-pi, pi]
XOm = np.where(np.abs(phi) < pi / 2, 40.0, 0.0)
# H(Omega): 2pi-periodic triangle, peak 1 at odd multiples of pi, half-width pi/4
r = Om % (2 * pi)
d = np.abs(r - pi)
HOm = np.maximum(0.0, 1.0 - d / (pi / 4))
YOm = np.zeros_like(Om)                      # Y = H*X = 0 (disjoint supports)

# ---------- Panel 4: y(t) = 0 ----------
t = np.linspace(-0.5, 0.5, 1000)
yt = np.zeros_like(t)

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle('Worksheet [3]:  ADC (fs=40) -> BPF H(Omega) -> DAC',
             fontsize=14, fontweight='bold')

ticks = [-2 * pi, -5 * pi / 4, -pi, -3 * pi / 4, -pi / 2, 0,
         pi / 2, 3 * pi / 4, pi, 5 * pi / 4, 2 * pi]
ticklabels = [r'$-2\pi$', r'$-5\pi/4$', r'$-\pi$', r'$-3\pi/4$', r'$-\pi/2$',
              '0', r'$\pi/2$', r'$3\pi/4$', r'$\pi$', r'$5\pi/4$', r'$2\pi$']

# ===== Panel 1 =====
ax = axes[0, 0]
ax.plot(w, Xw, 'b-', linewidth=2.5)
ax.fill_between(w, 0, Xw, color='b', alpha=0.2)
ax.set_title(r'(a) $X(\omega)$ - original CT signal', fontsize=12)
ax.set_xlabel(r'$\omega$ [rad/s]')
ax.set_ylabel('value')
ax.set_xlim(-30 * pi, 30 * pi)
ax.set_ylim(-0.3, 1.5)
ax.set_xticks([-20 * pi, 0, 20 * pi])
ax.set_xticklabels([r'$-20\pi$', '0', r'$20\pi$'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.text(0, 1.18, 'BW = 10 Hz', ha='center', fontsize=9)

# ===== Panel 2: X(Omega) vs H(Omega) (twin axis) =====
ax = axes[0, 1]
ax.plot(Om, XOm, 'b-', linewidth=1.8)
ax.fill_between(Om, 0, XOm, color='b', alpha=0.18)
ax.set_ylabel(r'$X(\Omega)$  (height $1/T=40$)', color='b')
ax.set_ylim(0, 52)
ax.tick_params(axis='y', labelcolor='b')
ax.text(0, 44, 'X (signal)', ha='center', fontsize=8, color='b')

ax2 = ax.twinx()
ax2.plot(Om, HOm, color='darkorange', linewidth=2.5)
ax2.fill_between(Om, 0, HOm, color='darkorange', alpha=0.3)
ax2.set_ylabel(r'$H(\Omega)$  (peak 1)', color='darkorange')
ax2.set_ylim(0, 1.3)
ax2.tick_params(axis='y', labelcolor='darkorange')
ax2.text(pi, 1.12, 'H (BPF)', ha='center', fontsize=8, color='darkorange')
ax2.text(-pi, 1.12, 'H (BPF)', ha='center', fontsize=8, color='darkorange')

ax.set_title(r'(b) $X(\Omega)$ vs $H(\Omega)$ - supports DISJOINT', fontsize=12)
ax.set_xlabel(r'$\Omega$ [rad/sample]')
ax.set_xlim(-2.7 * pi, 2.7 * pi)
ax.set_xticks(ticks)
ax.set_xticklabels(ticklabels, fontsize=7)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
# highlight the gaps (pi/2 .. 3pi/4) where neither covers
ax.axvspan(pi / 2, 3 * pi / 4, color='red', alpha=0.12)
ax.axvspan(-3 * pi / 4, -pi / 2, color='red', alpha=0.12)
ax.annotate('gap\n(no overlap)', xy=(0.625 * pi, 26), xytext=(1.45 * pi, 40),
            fontsize=8, ha='center', color='red',
            arrowprops=dict(arrowstyle='->', color='red'))

# ===== Panel 3: Y(Omega) = 0 =====
ax = axes[1, 0]
ax.plot(Om, YOm, color='purple', linewidth=2.5)
ax.set_title(r'(b-result) $Y(\Omega)=H(\Omega)X(\Omega)=0$', fontsize=12)
ax.set_xlabel(r'$\Omega$ [rad/sample]')
ax.set_ylabel(r'$Y(\Omega)$')
ax.set_xlim(-2.7 * pi, 2.7 * pi)
ax.set_ylim(-1.0, 1.6)
ax.set_xticks(ticks)
ax.set_xticklabels(ticklabels, fontsize=7)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.text(0, 0.9, r'$Y(\Omega)=0$  for all $\Omega$',
        ha='center', fontsize=12, color='purple')

# ===== Panel 4: y(t) = 0 =====
ax = axes[1, 1]
ax.plot(t, yt, color='purple', linewidth=2.5)
ax.set_title(r'(c) $y(t)=0$  (DAC of zero)', fontsize=12)
ax.set_xlabel('t [s]')
ax.set_ylabel(r'$y(t)$')
ax.set_xlim(-0.5, 0.5)
ax.set_ylim(-1.0, 1.6)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.text(0, 0.9, r'$y(t)=0$', ha='center', fontsize=12, color='purple')

plt.tight_layout(rect=[0, 0, 1, 0.97])
fname = 'worksheet_15_2_q3_spectra.png'
plt.savefig(os.path.join(outdir, fname), dpi=120, bbox_inches='tight')
print(f"Saved: {fname}")
