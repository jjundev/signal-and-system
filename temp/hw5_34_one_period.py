import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi/4
Omega = pi/8   # Region I example

def Y(t):
    tf = np.mod(t + pi, 2*pi) - pi
    return 2 - (2/pi)*np.abs(tf)

tt = np.linspace(-3*pi, 3*pi, 6000)

fig, ax = plt.subplots(figsize=(13, 4.6))
fig.suptitle(r'Periodic convolution integrates ONE period only  —  only the $k{=}0$ rect of $X(\Omega-\tau)$ counts'
             + r'   ($B=\pi/4,\ \Omega=\pi/8$, case I)', fontsize=12, fontweight='bold')

# fixed Y
ax.plot(tt, Y(tt), 'k-', linewidth=1.8, label=r'$Y(\tau)$ (fixed)')

# the one-period integration window [-pi, pi]
ax.axvline(-pi, color='green', linestyle='-', linewidth=1.5)
ax.axvline(pi, color='green', linestyle='-', linewidth=1.5)
ax.text(0, 2.25, r'one period  $[-\pi,\ \pi]$', ha='center', fontsize=10, color='green')

# X(Omega - tau) replicas: rects centered at tau = Omega + 2*pi*k
for k in (-1, 0, 1):
    c = Omega + 2*pi*k
    L, R = c - B, c + B
    if k == 0:
        ax.axvspan(L, R, color='tab:green', alpha=0.25, zorder=1)
        # overlap area (Y over this rect) hatched
        m = (tt >= L) & (tt <= R)
        ax.fill_between(tt[m], 0, Y(tt[m]), color='tab:green', alpha=0.45, zorder=2)
        ax.text(c, -0.45, 'k=0\nCOUNTS', ha='center', fontsize=9, color='tab:green', fontweight='bold')
    else:
        ax.axvspan(L, R, color='gray', alpha=0.20, zorder=1)
        ax.text(c, -0.45, f'k={k}\nother period\n(excluded)', ha='center', fontsize=8.5, color='gray')

ax.set_xticks([-2*pi, -pi, 0, pi, 2*pi])
ax.set_xticklabels([r'$-2\pi$', r'$-\pi$', '0', r'$\pi$', r'$2\pi$'])
ax.set_yticks([0, 1, 2])
ax.set_xlim(-3*pi, 3*pi); ax.set_ylim(-0.9, 2.4)
ax.set_xlabel(r'$\tau$'); ax.set_ylabel(r'$Y(\tau)$')
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(fontsize=9, loc='upper right')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_one_period.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_one_period.png")
