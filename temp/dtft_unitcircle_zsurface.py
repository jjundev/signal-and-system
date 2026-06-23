import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# x[n] = a^n u[n]  ->  X(z) = z/(z-a),  pole at z=a
# DTFT = X(z) on |z|=1  (unit circle)

a = 0.7                       # |a|<1  -> stable, DTFT exists

# ---- grid over z-plane ----
N = 320
re = np.linspace(-1.8, 1.8, N)
im = np.linspace(-1.8, 1.8, N)
RE, IM = np.meshgrid(re, im)
Z = RE + 1j*IM
H = np.abs(Z/(Z - a))
CAP = 6.0
Hc = np.clip(H, 0, CAP)

theta = np.linspace(0, 2*np.pi, 600)
zc = np.exp(1j*theta)
hc = np.clip(np.abs(zc/(zc - a)), 0, CAP)   # height along unit circle = |DTFT|

fig = plt.figure(figsize=(15.5, 11))

# ============ Panel 1: 3D magnitude surface + unit-circle trace ============
ax1 = fig.add_subplot(2, 2, 1, projection='3d')
ax1.plot_surface(RE, IM, Hc, cmap='viridis', alpha=0.80,
                 rstride=4, cstride=4, linewidth=0, antialiased=True)
# unit circle trace (the DTFT)
ax1.plot(np.cos(theta), np.sin(theta), hc, color='red', lw=3.5, zorder=10)
# its shadow on the floor
ax1.plot(np.cos(theta), np.sin(theta), np.zeros_like(theta),
         color='red', lw=1.2, ls='--', alpha=0.7)
ax1.scatter([a], [0], [0], color='black', s=40)
ax1.text(a, 0, 0.4, ' pole z=a', color='black', fontsize=9)
ax1.set_title('|X(z)| surface over the z-plane\nRED = trace on the unit circle  =  the DTFT',
              fontsize=11, pad=0)
ax1.set_xlabel('Re(z)'); ax1.set_ylabel('Im(z)'); ax1.set_zlabel('|X(z)|')
ax1.view_init(elev=32, azim=-60)

# ============ Panel 2: the DTFT = unwrapped red trace ============
ax2 = fig.add_subplot(2, 2, 2)
ax2.plot(theta, hc, color='red', lw=3)
ax2.fill_between(theta, hc, color='red', alpha=0.10)
ax2.set_title('Unwrap that red circle  ->  |X(e^{j\\omega})|  (the DTFT)', fontsize=11)
ax2.set_xlabel('\\omega  (one trip around the unit circle = 0 .. 2\\pi)')
ax2.set_ylabel('|X(e^{j\\omega})|')
ax2.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
ax2.set_xticklabels(['0', '\\pi/2', '\\pi', '3\\pi/2', '2\\pi'])
ax2.grid(alpha=0.3)
ax2.annotate('peak near \\omega=0\n(pole at z=a is\nclosest to the circle here)',
             xy=(0.05, hc[0]), xytext=(1.0, hc.max()*0.8),
             arrowprops=dict(arrowstyle='->', color='gray'), fontsize=8)

# ============ Panel 3: case |a|<1  -> unit circle INSIDE roc ============
def plot_zplane(ax, apole, title):
    # ROC = |z| > |a|  (everything outside the pole radius)
    rmax = 1.9
    ang = np.linspace(0, 2*np.pi, 400)
    # shade ROC: outside circle radius |a|
    big = plt.Circle((0,0), rmax, color='tab:green', alpha=0.12)
    hole = plt.Circle((0,0), abs(apole), color='white', alpha=1.0, zorder=2)
    ax.add_patch(big); ax.add_patch(hole)
    ax.plot(abs(apole)*np.cos(ang), abs(apole)*np.sin(ang),
            color='tab:green', ls=':', lw=1.5, zorder=3)
    # unit circle
    ax.plot(np.cos(ang), np.sin(ang), color='red', lw=2.5, zorder=4)
    # pole
    ax.scatter([apole],[0], marker='x', color='black', s=90, lw=2.5, zorder=5)
    ax.text(apole, 0.12, ' a', fontsize=11)
    ax.axhline(0, color='gray', lw=0.6); ax.axvline(0, color='gray', lw=0.6)
    ax.set_xlim(-rmax, rmax); ax.set_ylim(-rmax, rmax)
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=11)
    ax.set_xlabel('Re(z)'); ax.set_ylabel('Im(z)')

ax3 = fig.add_subplot(2, 2, 3)
plot_zplane(ax3, 0.7, 'CASE |a|<1 :  unit circle INSIDE ROC (green)\n-> DTFT EXISTS')
ax3.text(-1.75, -1.7, 'red unit circle sits inside green ROC\n=> can evaluate X on it => DTFT ok',
         fontsize=8, color='tab:green')

# ============ Panel 4: case |a|>1  -> unit circle OUTSIDE roc ============
ax4 = fig.add_subplot(2, 2, 4)
plot_zplane(ax4, 1.4, 'CASE |a|>1 :  unit circle OUTSIDE ROC (in the hole)\n-> DTFT DOES NOT EXIST')
ax4.text(-1.75, -1.7, 'red unit circle falls in the white hole\n=> X undefined there => signal grows, no DTFT',
         fontsize=8, color='tab:red')

fig.suptitle('DTFT = the Z-transform sliced along the unit circle (z = e^{j\\omega})',
             fontsize=14, fontweight='bold')
fig.tight_layout(rect=[0, 0, 1, 0.96])
out = 'C:/Users/Hyunjun/Desktop/현준대학/신호및시스템/temp/dtft_unitcircle_zsurface.png'
fig.savefig(out, dpi=130, bbox_inches='tight')
print('saved', out)
