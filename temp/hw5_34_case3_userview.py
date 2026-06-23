import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi/4
Omega = 0.9*pi   # Region III

def Y(t):
    tf = np.mod(t + pi, 2*pi) - pi
    return 2 - (2/pi)*np.abs(tf)

# user's view: integrate Y(Omega - tau) over fixed window tau in [-B, B]
tau = np.linspace(-1.4*pi, 1.4*pi, 4000)
yflip = Y(Omega - tau)          # flipped-shifted triangle as function of tau

valley = Omega - pi             # split point inside window
peak = Omega                    # peak (outside window, to the right)

fig, ax = plt.subplots(figsize=(11, 4.5))
fig.suptitle(r'HW5 [34] case III  (your way: fixed $X=[-B,B]$, slide $Y(\Omega-\tau)$)'
             + r'   ($B=\pi/4,\ \Omega=0.9\pi$)', fontsize=12, fontweight='bold')

# flipped sliding triangle
ax.plot(tau, yflip, 'k-', linewidth=2, label=r'$Y(\Omega-\tau)$  (flipped, shifted by $\Omega$)')

# fixed window X = [-B, B]
ax.axvspan(-B, B, color='gold', alpha=0.18)
ax.axvline(-B, color='gray', linestyle='--', linewidth=1)
ax.axvline(B, color='gray', linestyle='--', linewidth=1)
ax.annotate(r'$-B$', xy=(-B, 0), xytext=(-B, -0.33), ha='center', fontsize=10, color='gray')
ax.annotate(r'$+B$', xy=(B, 0), xytext=(B, -0.33), ha='center', fontsize=10, color='gray')

# two sub-areas inside the window, split at tau = Omega - pi
m_right = (tau >= valley) & (tau <= B)      # u = Omega-tau in (0, pi): internal branch
m_left = (tau >= -B) & (tau <= valley)      # u > pi: rising branch
ax.fill_between(tau[m_right], 0, Y(Omega - tau[m_right]), color='tab:blue', alpha=0.45,
                label=r'$\tau>\Omega-\pi:\ \ 2-\frac{2}{\pi}(\Omega-\tau)$')
ax.fill_between(tau[m_left], 0, Y(Omega - tau[m_left]), color='tab:red', alpha=0.45,
                label=r'$\tau<\Omega-\pi:\ \ \frac{2}{\pi}(\Omega-\tau)-2$')

# valley (split) marker
ax.scatter([valley], [0], color='purple', s=70, zorder=6)
ax.annotate(r'valley  $\tau=\Omega-\pi$' + '\n(split point)', xy=(valley, 0),
            xytext=(valley-0.1, 0.7), fontsize=10, color='purple', ha='center',
            arrowprops=dict(arrowstyle='->', color='purple'))

# peak outside window
ax.scatter([peak], [2], color='black', s=40, zorder=6)
ax.annotate(r'peak $\tau=\Omega$ (outside window)', xy=(peak, 2),
            xytext=(peak-0.2, 2.05), fontsize=9, ha='right')

ax.set_xticks([-pi, 0, pi])
ax.set_xticklabels([r'$-\pi$', '0', r'$\pi$'])
ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['0', '1', '2'])
ax.set_xlim(-1.4*pi, 1.4*pi); ax.set_ylim(-0.4, 2.4)
ax.set_xlabel(r'$\tau$'); ax.set_ylabel(r'$Y(\Omega-\tau)$')
ax.axhline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(fontsize=9, loc='upper left')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_case3_userview.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_case3_userview.png")
