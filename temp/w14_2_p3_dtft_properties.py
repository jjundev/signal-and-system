import matplotlib.pyplot as plt
import numpy as np

PI = np.pi

# ---- periodic base shapes (period 2pi) ----
def wrap(Om):
    return ((Om + PI) % (2 * PI)) - PI

def X_per(Om):
    w = wrap(Om)
    return np.where(np.abs(w) <= PI / 2, 1.0, 0.0)        # rect, half-width pi/2

def Y_per(Om):
    w = wrap(Om)
    a = 3 * PI / 4                                        # triangle base half-width
    return np.clip(1.0 - np.abs(w) / a, 0.0, None)

Om = np.linspace(-3 * PI, 3 * PI, 6000)

# pi-formatted x ticks
xt = np.array([-3, -2, -1, 0, 1, 2, 3]) * PI
xl = [r'$-3\pi$', r'$-2\pi$', r'$-\pi$', '0', r'$\pi$', r'$2\pi$', r'$3\pi$']

def setup(ax, title, ylim):
    ax.axhline(0, color='k', linewidth=0.5)
    ax.axvline(0, color='k', linewidth=0.5)
    ax.grid(alpha=0.3)
    ax.set_xlim(-3 * PI, 3 * PI)
    ax.set_ylim(*ylim)
    ax.set_xticks(xt); ax.set_xticklabels(xl)
    ax.set_xlabel(r'$\Omega$')
    ax.set_title(title, fontsize=12)

fig, axes = plt.subplots(4, 2, figsize=(14, 16))
fig.suptitle('Worksheet 14wk-2nd  [3] DTFT Properties', fontsize=15, fontweight='bold')

# (0,0) X(Om) reference
ax = axes[0, 0]
ax.plot(Om, X_per(Om), 'b-', linewidth=2.5)
setup(ax, r'$X(\Omega)$ : rect, $|\Omega|\leq\pi/2$, height 1', (-0.3, 1.4))

# (0,1) Y(Om) reference
ax = axes[0, 1]
ax.plot(Om, Y_per(Om), 'b-', linewidth=2.5)
setup(ax, r'$Y(\Omega)$ : triangle, base half-width $3\pi/4$', (-0.3, 1.4))

# (1,0) (a) |X_ts| amplitude  (unchanged)
ax = axes[1, 0]
ax.plot(Om, X_per(Om), color='purple', linewidth=2.5)
setup(ax, r'(a) $|X_{ts}(\Omega)|=|X(\Omega)|$  (unchanged)', (-0.3, 1.4))

# (1,1) (a) phase = -3 Om on support of X
ax = axes[1, 1]
supp = X_per(Om) > 0.5
ph = -3.0 * Om
ax.plot(Om, ph, color='gray', linestyle='--', linewidth=1.0, alpha=0.6,
        label=r'$-3\Omega$ (slope $-3$)')
ph_supp = np.where(supp, ph, np.nan)
ax.plot(Om, ph_supp, color='r', linewidth=3.0, label='phase on support')
setup(ax, r'(a) $\angle X_{ts}(\Omega)=-3\Omega$  (linear phase)', (-30, 30))
ax.legend(fontsize=9, loc='upper right')

# (2,0) (b) X_fs = 1/2[X(Om-pi/4)+X(Om+pi/4)]
ax = axes[2, 0]
Xfs = 0.5 * (X_per(Om - PI / 4) + X_per(Om + PI / 4))
ax.plot(Om, Xfs, color='b', linewidth=2.5)
ax.axhline(0.5, color='gray', linestyle=':', linewidth=1.0, alpha=0.7)
ax.axhline(1.0, color='gray', linestyle=':', linewidth=1.0, alpha=0.7)
setup(ax, r'(b) $X_{fs}(\Omega)=\frac{1}{2}[X(\Omega-\frac{\pi}{4})+X(\Omega+\frac{\pi}{4})]$', (-0.3, 1.4))
ax.text(0, 1.08, '1', ha='center', fontsize=10)
ax.text(PI / 2, 0.58, r'$\frac{1}{2}$', ha='center', fontsize=10)

# (2,1) (c) Y_fs = 1/2[Y(Om-pi/2)+Y(Om+pi/2)]
ax = axes[2, 1]
Yc1 = 0.5 * Y_per(Om - PI / 2)
Yc2 = 0.5 * Y_per(Om + PI / 2)
ax.plot(Om, Yc1, color='g', linestyle='--', linewidth=1.3, alpha=0.7,
        label=r'$\frac{1}{2}Y(\Omega-\frac{\pi}{2})$')
ax.plot(Om, Yc2, color='r', linestyle='--', linewidth=1.3, alpha=0.7,
        label=r'$\frac{1}{2}Y(\Omega+\frac{\pi}{2})$')
ax.plot(Om, Yc1 + Yc2, color='b', linewidth=2.5, label='sum')
setup(ax, r'(c) $Y_{fs}(\Omega)=\frac{1}{2}[Y(\Omega-\frac{\pi}{2})+Y(\Omega+\frac{\pi}{2})]$', (-0.3, 0.75))
ax.legend(fontsize=8, loc='upper right')
ax.scatter([0], [1.0 / 3], color='b', s=35, zorder=6)
ax.text(0, 0.40, r'$\frac{1}{3}$', ha='center', fontsize=10)

# (3,0) (d) X*Y -> X(Om)Y(Om) truncated triangle
ax = axes[3, 0]
prod = X_per(Om) * Y_per(Om)
ax.plot(Om, prod, color='b', linewidth=2.5)
ax.scatter([-PI / 2, PI / 2], [1.0 / 3, 1.0 / 3], color='b', s=40, zorder=6)
ax.text(PI / 2 + 0.25, 1.0 / 3 + 0.04, r'$\frac{1}{3}$', fontsize=10)
setup(ax, r'(d) $X(\Omega)Y(\Omega)$ : triangle truncated at $|\Omega|=\pi/2$', (-0.3, 1.4))

# (3,1) energy summary text
ax = axes[3, 1]
ax.axis('off')
ax.text(0.05, 0.85, '(e)  Parseval energy', fontsize=13, fontweight='bold')
ax.text(0.10, 0.62,
        r'$E_x=\frac{1}{2\pi}\int_{-\pi/2}^{\pi/2}1\,d\Omega=\frac{1}{2\pi}\cdot\pi=\frac{1}{2}$',
        fontsize=13)
ax.text(0.10, 0.40,
        r'$E_y=\frac{1}{2\pi}\int_{-3\pi/4}^{3\pi/4}\!\!\left(1-\frac{|\Omega|}{3\pi/4}\right)^2 d\Omega'
        r'=\frac{1}{2\pi}\cdot\frac{\pi}{2}=\frac{1}{4}$',
        fontsize=13)

plt.tight_layout(rect=[0, 0, 1, 0.98])
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\w14_2_p3_dtft_properties.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: w14_2_p3_dtft_properties.png")
