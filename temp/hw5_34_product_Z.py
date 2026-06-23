import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi / 4  # B < pi/2 so all three regions appear

# ---- periodic triangle Y(u): peak 2 at 0, zero at +/-pi, period 2pi ----
def Y(u):
    uf = np.mod(u + pi, 2*pi) - pi      # fold to [-pi, pi]
    return 2 - (2/pi)*np.abs(uf)

# ---- numeric ground truth: Z(W) = (1/2pi) * integral_{W-B}^{W+B} Y(u) du ----
def Z_numeric(W):
    uu = np.linspace(W - B, W + B, 4000)
    return np.trapezoid(Y(uu), uu) / (2*pi)

# ---- corrected analytic piecewise (0 <= W <= pi), then mirror + period ----
def Z_analytic_base(W):
    W = np.abs(W)
    if W < B:                                   # Region I
        return 2*B/pi - (B**2 + W**2)/pi**2
    elif W <= pi - B:                           # Region II
        return 2*B/pi - (2*B/pi**2)*W
    else:                                       # Region III
        return 1 - (2/pi)*W + (W**2 + B**2)/pi**2

def Z_analytic(W):
    Wf = np.mod(W + pi, 2*pi) - pi              # fold to [-pi, pi]
    return Z_analytic_base(Wf)

Omega = np.linspace(-2*pi, 2*pi, 4000)
Zn = np.array([Z_numeric(w) for w in Omega])
Za = np.array([Z_analytic(w) for w in Omega])

# key values (B = pi/4)
Z0   = 2*B/pi - B**2/pi**2          # 7/16
ZB   = 2*B/pi - 2*B**2/pi**2        # 3/8
ZpB  = 2*B/pi - (2*B/pi**2)*(pi-B)  # 1/8
Zpi  = B**2/pi**2                   # 1/16

ticks_x = [-2*pi, -pi, -(pi-B), -B, 0, B, pi-B, pi, 2*pi]
tick_labels = [r'$-2\pi$', r'$-\pi$', r'$-\frac{3\pi}{4}$', r'$-\frac{\pi}{4}$',
               '0', r'$\frac{\pi}{4}$', r'$\frac{3\pi}{4}$', r'$\pi$', r'$2\pi$']

fig, ax = plt.subplots(figsize=(12, 5.5))
fig.suptitle(r'HW5 [34]  $z[n]=x[n]\cdot y[n]$  (time product)  $\Rightarrow$  '
             r'$Z(\Omega)=\frac{1}{2\pi}\,X \circledast Y$,   $B=\pi/4$',
             fontsize=13, fontweight='bold')

# region shading on base period [0,pi] and its mirror [-pi,0]
for sgn in (+1, -1):
    ax.axvspan(sgn*0, sgn*B, color='orange', alpha=0.10)
    ax.axvspan(sgn*B, sgn*(pi-B), color='green', alpha=0.08)
    ax.axvspan(sgn*(pi-B), sgn*pi, color='red', alpha=0.10)

ax.plot(Omega, Zn, color='purple', linewidth=5, alpha=0.30,
        label='numeric (periodic conv.)')
ax.plot(Omega, Za, 'b-', linewidth=2.2, label='corrected analytic')

# key points on [0,pi]
for (xx, yy, lab) in [(0, Z0, '7/16'), (B, ZB, '3/8'),
                      (pi-B, ZpB, '1/8'), (pi, Zpi, '1/16')]:
    ax.scatter([xx], [yy], color='b', s=45, zorder=6)
    ax.annotate(lab, xy=(xx, yy), xytext=(xx+0.08, yy+0.018),
                fontsize=9, color='b')

# region boundary guides
for xb in [B, pi-B]:
    for s in (+1, -1):
        ax.axvline(s*xb, color='gray', linestyle='--', linewidth=1, alpha=0.5)

# region labels
ax.text(B/2, 0.46, 'I', ha='center', fontsize=11, color='darkorange', fontweight='bold')
ax.text((B+pi-B)/2, 0.46, 'II', ha='center', fontsize=11, color='green', fontweight='bold')
ax.text((pi-B+pi)/2, 0.46, 'III', ha='center', fontsize=11, color='red', fontweight='bold')

ax.set_xlabel(r'$\Omega$')
ax.set_ylabel(r'$Z(\Omega)$')
ax.set_xlim(-2*pi, 2*pi)
ax.set_ylim(-0.03, 0.52)
ax.set_xticks(ticks_x); ax.set_xticklabels(tick_labels)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(fontsize=9, loc='upper right')

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_34_product_Z.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: hw5_34_product_Z.png")
print(f"Z(0)={Z0:.4f}  Z(B)={ZB:.4f}  Z(pi-B)={ZpB:.4f}  Z(pi)={Zpi:.4f}")
print(f"max|analytic-numeric| = {np.max(np.abs(Za-Zn)):.2e}")
