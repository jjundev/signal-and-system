import matplotlib.pyplot as plt
import numpy as np

def X_triangle(Omega, B, peak=2.0):
    Om = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Om) <= B, peak * (1.0 - np.abs(Om) / B), 0.0)

def Y_dtft(Omega, Omega0, B):
    return 0.5 * (X_triangle(Omega - Omega0, B) + X_triangle(Omega + Omega0, B))

pi = np.pi
Om = np.linspace(-1.4*pi, 1.4*pi, 9000)

fig, axes = plt.subplots(1, 2, figsize=(15, 6), gridspec_kw={'wspace': 0.22})
fig.suptitle('Applying  H=2(1−d/B),  flat half-width=min(d, B−d),  base half-width=d+B',
             fontsize=14, fontweight='bold', y=0.99)

def annotate_vertex(ax, x, y, txt, clr, dx, dy, ha='center'):
    ax.scatter([x], [y], color=clr, s=55, zorder=6)
    ax.annotate(txt, xy=(x, y), xytext=(x+dx, y+dy), fontsize=9.5, color=clr,
                ha=ha, va='center',
                arrowprops=dict(arrowstyle='->', color=clr, lw=1.1),
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=clr, lw=0.8, alpha=0.9))

xt = [-pi, -pi/2, 0, pi/2, pi]
xl = [r'$-\pi$', r'$-\frac{\pi}{2}$', r'$0$', r'$\frac{\pi}{2}$', r'$\pi$']

# ============ PANEL 1: TALL TRAPEZOID  (d < B/2) ============
ax = axes[0]
B, Om0 = pi/2, pi/8          # d = Om0 = pi/8 < B/2 = pi/4
d = Om0
Y = Y_dtft(Om, Om0, B)
H = 2*(1 - d/B)              # 3/2
fw = min(d, B-d)            # pi/8
kx = max(d, B-d)           # 3pi/8
ky = 2*d/B                  # 1/2
bw = d + B                  # 5pi/8

ax.fill_between(Om, 0, Y, where=(Y>1e-6), color='darkviolet', alpha=0.13)
ax.plot(Om, Y, color='darkviolet', linewidth=2.6)
ax.axhline(1.0, color='gray', linestyle=':', linewidth=0.8, alpha=0.6)
ax.text(-1.33*pi, 1.04, 'copy peak = 1', fontsize=8.5, color='gray')

annotate_vertex(ax, 0, H, 'flat-top center\nheight H = 2(1−d/B) = 3/2\n(this IS the maximum)', 'crimson', -0.05*pi, 0.42, 'center')
annotate_vertex(ax, fw, H, 'flat corner\n±min(d, B−d) = ±π/8', 'royalblue', 0.42*pi, 0.30)
annotate_vertex(ax, kx, ky, 'KINK (extra point)\nat ±max(d, B−d)=±3π/8\nheight 2d/B = 1/2', 'seagreen', 0.30*pi, 0.40)
annotate_vertex(ax, bw, 0, 'base ±(d+B)=±5π/8', 'darkorange', 0.15*pi, 0.33)

ax.axhline(0, color='k', linewidth=0.5); ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.18); ax.set_xlim(-1.4*pi, 1.4*pi); ax.set_ylim(-0.12, 2.05)
ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=9)
ax.set_yticks([0, 0.5, 1, 1.5]); ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Y(\Omega)$')
ax.set_title(r'tall trapezoid:  $d<B/2$   ($d=\pi/8,\ B=\pi/2$)',
             fontsize=12, color='darkviolet', fontweight='bold')

# ============ PANEL 2: CAMEL  (B/2 < d < B) ============
ax = axes[1]
B, Om0 = pi/2, 3*pi/8        # d = 3pi/8,  B/2 = pi/4 < d < B = pi/2
d = Om0
Y = Y_dtft(Om, Om0, B)
H = 2*(1 - d/B)             # 1/2  (valley plateau)
fw = min(d, B-d)           # pi/8
hx = max(d, B-d)           # 3pi/8 = d
hy = 1.0                    # hump peak
bw = d + B                  # 7pi/8

ax.fill_between(Om, 0, Y, where=(Y>1e-6), color='darkorange', alpha=0.13)
ax.plot(Om, Y, color='darkorange', linewidth=2.6)
ax.axhline(1.0, color='gray', linestyle=':', linewidth=0.8, alpha=0.6)

annotate_vertex(ax, 0, H, 'valley center\nheight H = 2(1−d/B) = 1/2\n(this is the MINIMUM, not peak)', 'crimson', 0.0, 0.5, 'center')
annotate_vertex(ax, fw, H, 'plateau corner\n±min(d, B−d)=±π/8', 'royalblue', -0.30*pi, -0.30, 'center')
annotate_vertex(ax, hx, hy, 'HUMP peak (extra point)\nat ±d=±3π/8, height 1', 'seagreen', 0.32*pi, 0.30)
annotate_vertex(ax, bw, 0, 'base ±(d+B)=±7π/8', 'darkviolet', 0.10*pi, 0.33)

ax.axhline(0, color='k', linewidth=0.5); ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.18); ax.set_xlim(-1.4*pi, 1.4*pi); ax.set_ylim(-0.12, 2.05)
ax.set_xticks(xt); ax.set_xticklabels(xl, fontsize=9)
ax.set_yticks([0, 0.5, 1, 1.5]); ax.set_xlabel(r'$\Omega$'); ax.set_ylabel(r'$Y(\Omega)$')
ax.set_title(r'camel:  $B/2<d<B$   ($d=3\pi/8,\ B=\pi/2$)',
             fontsize=12, color='darkorange', fontweight='bold')

plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_vertex_recipe.png',
            dpi=120, bbox_inches='tight')
print("Saved: hw5_32_vertex_recipe.png")
