import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi/4   # only for drawing the shape; ALL labels stay symbolic in B

def Zbase(W):   # 0 <= W <= pi
    W = np.abs(W)
    if W < B:
        return 2*B/pi - (B**2 + W**2)/pi**2
    elif W <= pi - B:
        return 2*B/pi - (2*B/pi**2)*W
    else:
        return 1 - (2/pi)*W + (W**2 + B**2)/pi**2

def Z(W):
    Wf = np.mod(W + pi, 2*pi) - pi
    return Zbase(Wf)

Omega = np.linspace(-pi, pi, 3000)
ZZ = np.array([Z(w) for w in Omega])

# key symbolic values
Z0 = 2*B/pi - B**2/pi**2
ZB = 2*B/pi - 2*B**2/pi**2
ZpB = 2*B**2/pi**2
Zpi = B**2/pi**2

fig, ax = plt.subplots(figsize=(12, 5.5))
fig.suptitle(r'HW5 [34]   $Z(\Omega)$ for general $B$  ($B<\pi/2$),   even & $2\pi$-periodic',
             fontsize=13, fontweight='bold')

# region shading (both sides)
for s in (+1, -1):
    ax.axvspan(0, s*B, color='orange', alpha=0.10)
    ax.axvspan(s*B, s*(pi-B), color='green', alpha=0.08)
    ax.axvspan(s*(pi-B), s*pi, color='red', alpha=0.10)

ax.plot(Omega, ZZ, 'b-', linewidth=2.6)

# key points
for (x, y) in [(0, Z0), (B, ZB), (pi-B, ZpB), (pi, Zpi), (-B, ZB), (-(pi-B), ZpB), (-pi, Zpi)]:
    ax.scatter([x], [y], color='b', s=45, zorder=6)

# symbolic value labels (right half)
ax.annotate(r'$Z(0)=\frac{2B}{\pi}-\frac{B^2}{\pi^2}$', xy=(0, Z0),
            xytext=(0.15, Z0+0.012), fontsize=11, color='b')
ax.annotate(r'$\frac{2B}{\pi}-\frac{2B^2}{\pi^2}$', xy=(B, ZB),
            xytext=(B+0.12, ZB+0.005), fontsize=10, color='b')
ax.annotate(r'$\frac{2B^2}{\pi^2}$', xy=(pi-B, ZpB),
            xytext=(pi-B+0.05, ZpB+0.02), fontsize=10, color='b')
ax.annotate(r'$\frac{B^2}{\pi^2}$', xy=(pi, Zpi),
            xytext=(pi-0.45, Zpi+0.02), fontsize=10, color='b')

# region piecewise formulas
ax.text(0.0, 0.55,
        '\n'.join([
            r'I  $(0\leq\Omega<B):\ \ \frac{2B}{\pi}-\frac{\Omega^2+B^2}{\pi^2}$',
        ]), fontsize=10, color='darkorange', ha='center', va='top')
ax.text(-pi*0.97, 0.55,
        r'II  $(B\leq\Omega\leq\pi-B):\ \frac{2B}{\pi}-\frac{2B}{\pi^2}\Omega$',
        fontsize=10, color='green', ha='left', va='top')
ax.text(-pi*0.97, 0.50,
        r'III $(\pi-B<\Omega\leq\pi):\ 1-\frac{2}{\pi}\Omega+\frac{\Omega^2+B^2}{\pi^2}$',
        fontsize=10, color='red', ha='left', va='top')

# region letters
ax.text(B/2, 0.60, 'I', ha='center', color='darkorange', fontsize=12, fontweight='bold')
ax.text((B+pi-B)/2, 0.60, 'II', ha='center', color='green', fontsize=12, fontweight='bold')
ax.text((pi-B+pi)/2, 0.60, 'III', ha='center', color='red', fontsize=12, fontweight='bold')

# symbolic x ticks
xt = [-pi, -(pi-B), -B, 0, B, pi-B, pi]
xl = [r'$-\pi$', r'$-(\pi-B)$', r'$-B$', '0', r'$B$', r'$\pi-B$', r'$\pi$']
ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=10)
for xb in [B, pi-B]:
    for s in (+1, -1):
        ax.axvline(s*xb, color='gray', linestyle='--', linewidth=1, alpha=0.5)

ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-pi, pi); ax.set_ylim(0, 0.66)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_Z_symbolic_B.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_Z_symbolic_B.png")
