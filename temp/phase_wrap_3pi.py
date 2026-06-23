import matplotlib.pyplot as plt
import numpy as np

pi = np.pi

# ----- frequency grids for region (ii): 20 < |f| <= 40 -----
fp = np.linspace(20.0001, 40, 600)      # positive band
fn = np.linspace(-40, -20.0001, 600)    # negative band

# raw (natural) phase before wrapping
raw_p = pi - pi * fp / 10          # -> ranges from -pi (f=20+) down to -3pi (f=40)
raw_n = -pi - pi * fn / 10         # -> ranges from +pi (f=-20) up to +3pi (f=-40)

# wrapped phase, forced into [-pi, pi]
wrap_p = 3 * pi - pi * fp / 10     # +2pi correction
wrap_n = -3 * pi - pi * fn / 10    # -2pi correction (odd symmetry)

yt = np.array([-3, -2, -1, 0, 1, 2, 3]) * pi
ytl = [r'$-3\pi$', r'$-2\pi$', r'$-\pi$', '0', r'$\pi$', r'$2\pi$', r'$3\pi$']

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# =================== LEFT: why 3pi (positive band) ===================
ax = axes[0]
# allowed band [-pi, pi]
ax.axhspan(-pi, pi, color='green', alpha=0.10, label=r'allowed $[-\pi,\pi]$')
ax.axhline(pi, color='green', linewidth=1.0, linestyle=':')
ax.axhline(-pi, color='green', linewidth=1.0, linestyle=':')

# raw phase (out of range)
ax.plot(fp, raw_p, color='gray', linestyle='--', linewidth=2.0,
        label=r'raw $\pi-\frac{\pi f}{10}$  (out of range)')
# wrapped phase
ax.plot(fp, wrap_p, color='b', linewidth=2.5,
        label=r'wrapped $3\pi-\frac{\pi f}{10}$')

# +2pi correction arrow at f = 30 (raw = -2pi, wrapped = 0)
ax.annotate('', xy=(30, 0), xytext=(30, -2 * pi),
            arrowprops=dict(arrowstyle='->', color='red', lw=2.2))
ax.text(30.6, -pi, r'$+2\pi$', color='red', fontsize=14, va='center')

# endpoint markers on wrapped curve
ax.scatter([20, 40], [pi, -pi], color='b', s=55, zorder=5)
ax.text(20.2, pi + 0.25, r'$\pi$', color='b', fontsize=12)
ax.text(38.2, -pi - 0.55, r'$-\pi$', color='b', fontsize=12)

ax.set_title(r'Why $3\pi$ ?  ($20<f\leq40$ Hz)', fontsize=13)
ax.set_xlabel('f  (Hz)')
ax.set_ylabel('phase  (rad)')
ax.set_xlim(18, 42)
ax.set_ylim(-3.6 * pi, 1.6 * pi)
ax.set_yticks(yt)
ax.set_yticklabels(ytl)
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(loc='lower left', fontsize=9)

# =================== RIGHT: odd symmetry (both bands) ===================
ax = axes[1]
ax.axhspan(-pi, pi, color='green', alpha=0.10)
ax.axhline(pi, color='green', linewidth=1.0, linestyle=':')
ax.axhline(-pi, color='green', linewidth=1.0, linestyle=':')

ax.plot(fp, wrap_p, color='b', linewidth=2.5, label=r'$+f$:  $3\pi-\frac{\pi f}{10}$')
ax.plot(fn, wrap_n, color='r', linewidth=2.5, label=r'$-f$:  $-3\pi-\frac{\pi f}{10}$')

# odd symmetry sample points: f=25 -> +pi/2,  f=-25 -> -pi/2
ax.scatter([25], [pi / 2], color='b', s=60, zorder=5)
ax.scatter([-25], [-pi / 2], color='r', s=60, zorder=5)
ax.plot([-25, 25], [-pi / 2, pi / 2], color='gray', linestyle='--', linewidth=1.2, alpha=0.7)
ax.text(25.5, pi / 2 + 0.15, r'$+\frac{\pi}{2}$', color='b', fontsize=11)
ax.text(-31, -pi / 2 - 0.45, r'$-\frac{\pi}{2}$', color='r', fontsize=11)
ax.text(0, pi / 2 + 0.2, 'odd:  $\\angle Z(-f)=-\\angle Z(f)$',
        ha='center', fontsize=10, color='dimgray')

ax.set_title(r'Odd symmetry of phase ($z(t)$ real)', fontsize=13)
ax.set_xlabel('f  (Hz)')
ax.set_ylabel('phase  (rad)')
ax.set_xlim(-44, 44)
ax.set_ylim(-1.4 * pi, 1.4 * pi)
ax.set_yticks(np.array([-1, -0.5, 0, 0.5, 1]) * pi)
ax.set_yticklabels([r'$-\pi$', r'$-\frac{\pi}{2}$', '0', r'$\frac{\pi}{2}$', r'$\pi$'])
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(loc='lower right', fontsize=9)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\phase_wrap_3pi.png',
            dpi=120, bbox_inches='tight')
print("Saved: phase_wrap_3pi.png")
