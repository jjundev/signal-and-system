import matplotlib.pyplot as plt
import numpy as np

def X_triangle(Omega, B, peak=2.0):
    Om = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Om) <= B, peak * (1.0 - np.abs(Om) / B), 0.0)

def Y_dtft(Omega, Omega0, B):
    return 0.5 * (X_triangle(Omega - Omega0, B) + X_triangle(Omega + Omega0, B))

pi = np.pi
Om0, B = pi/6, pi/2
Om = np.linspace(-1.4*pi, 1.4*pi, 9000)
Y = Y_dtft(Om, Om0, B)

d = Om0
H = 2*(1 - d/B)            # 4/3
fw = min(d, B-d)          # pi/6
mx = max(d, B-d)          # pi/3
h2 = min(1.0, 2*d/B)      # 2/3
bw = d + B                 # 2pi/3

fig, ax = plt.subplots(figsize=(11, 5.6))
fig.suptitle(r'Example:  $\Omega_0=\pi/6,\ B=\pi/2$  ($d=\pi/6<B/2$)  →  tall trapezoid, ALIASED',
             fontsize=13, fontweight='bold')

# faint half-copies
ax.plot(Om, 0.5*X_triangle(Om - Om0, B), '--', color='gray', lw=0.9, alpha=0.7)
ax.plot(Om, 0.5*X_triangle(Om + Om0, B), '--', color='gray', lw=0.9, alpha=0.7)

ax.fill_between(Om, 0, Y, where=(Y > 1e-6), color='darkviolet', alpha=0.13)
ax.plot(Om, Y, color='darkviolet', linewidth=2.7)
ax.axhline(1.0, color='gray', linestyle=':', linewidth=0.8, alpha=0.6)
ax.text(-1.34*pi, 1.04, 'copy peak = 1', fontsize=8.5, color='gray')

pts = [(0, H, '①(0, 4/3)\nflat top = max', 'crimson', -0.02*pi, 0.40, 'center'),
       (fw, H, '②(π/6, 4/3)\nflat corner', 'royalblue', 0.30*pi, 0.34, 'center'),
       (mx, h2, '③(π/3, 2/3)\nkink', 'seagreen', 0.30*pi, 0.40, 'center'),
       (bw, 0, '④(2π/3, 0)\nbase', 'darkorange', 0.22*pi, 0.34, 'center')]
for x, y, txt, clr, dx, dy, ha in pts:
    ax.scatter([x], [y], color=clr, s=60, zorder=6)
    ax.annotate(txt, xy=(x, y), xytext=(x+dx, y+dy), fontsize=9.5, color=clr, ha=ha, va='center',
                arrowprops=dict(arrowstyle='->', color=clr, lw=1.1),
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=clr, lw=0.8, alpha=0.92))

ax.axhline(0, color='k', linewidth=0.5); ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.18)
ax.set_xlim(-1.4*pi, 1.4*pi); ax.set_ylim(-0.12, 2.05)
ax.set_xticks([-pi, -pi/2, -pi/6, 0, pi/6, pi/3, 2*pi/3, pi])
ax.set_xticklabels([r'$-\pi$', r'$-\frac{\pi}{2}$', r'$-\frac{\pi}{6}$', '0',
                    r'$\frac{\pi}{6}$', r'$\frac{\pi}{3}$', r'$\frac{2\pi}{3}$', r'$\pi$'], fontsize=9)
ax.set_yticks([0, 2/3, 1, 4/3]); ax.set_yticklabels(['0', '2/3', '1', '4/3'])
ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Y(\Omega)$')

plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_example_omega_pi6.png',
            dpi=120, bbox_inches='tight')
print("Saved: hw5_32_example_omega_pi6.png")
