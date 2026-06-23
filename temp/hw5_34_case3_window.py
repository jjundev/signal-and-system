import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi/4
Omega = 0.9*pi   # representative point in Region III (pi-B=0.75pi < 0.9pi < pi)

# periodic triangle Y
def Y(t):
    tf = np.mod(t + pi, 2*pi) - pi
    return 2 - (2/pi)*np.abs(tf)

tt = np.linspace(-0.5*pi, 2.3*pi, 4000)
yy = Y(tt)

L, R = Omega - B, Omega + B   # window edges

fig, ax = plt.subplots(figsize=(11, 4.5))
fig.suptitle(r'HW5 [34] case III :  window $[\Omega-B,\ \Omega+B]$ crosses the valley at $\tau=\pi$'
             + r'   ($B=\pi/4,\ \Omega=0.9\pi$)', fontsize=12, fontweight='bold')

# triangle Y(tau)
ax.plot(tt, yy, 'k-', linewidth=2, label=r'$Y(\tau)$')

# window
ax.axvspan(L, R, color='gold', alpha=0.20)
ax.axvline(L, color='gray', linestyle='--', linewidth=1)
ax.axvline(R, color='gray', linestyle='--', linewidth=1)

# shade the two sub-areas under Y inside the window
mask_left = (tt >= L) & (tt <= pi)
mask_right = (tt >= pi) & (tt <= R)
ax.fill_between(tt[mask_left], 0, Y(tt[mask_left]), color='tab:blue', alpha=0.45,
                label=r'falling branch  $2-\frac{2}{\pi}\tau$')
ax.fill_between(tt[mask_right], 0, Y(tt[mask_right]), color='tab:red', alpha=0.45,
                label=r'rising branch  $\frac{2}{\pi}\tau-2$')

# valley marker
ax.scatter([pi], [0], color='purple', s=70, zorder=6)
ax.annotate(r'valley  $\tau=\pi$' + '\n(split point)', xy=(pi, 0),
            xytext=(pi+0.15, 0.6), fontsize=10, color='purple',
            arrowprops=dict(arrowstyle='->', color='purple'))

# edge labels
ax.annotate(r'$\Omega-B$', xy=(L, 0), xytext=(L-0.05, -0.32), fontsize=10, ha='center', color='gray')
ax.annotate(r'$\Omega+B$', xy=(R, 0), xytext=(R+0.05, -0.32), fontsize=10, ha='center', color='gray')

# peaks/valleys reference ticks
ax.set_xticks([0, pi, 2*pi])
ax.set_xticklabels(['0', r'$\pi$', r'$2\pi$'])
ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['0', '1', '2'])
ax.set_xlim(-0.5*pi, 2.3*pi); ax.set_ylim(-0.4, 2.3)
ax.set_xlabel(r'$\tau$'); ax.set_ylabel(r'$Y(\tau)$')
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(fontsize=9, loc='upper center', ncol=2)

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_case3_window.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_case3_window.png")
