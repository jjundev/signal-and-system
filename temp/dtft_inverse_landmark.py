import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi / 2                 # band edge (half-bandwidth in Omega)
first_zero = 2 * pi / B    # = 4
peak_t = B / pi            # = 0.5

def sinc_safe(x):
    return np.sinc(x)      # numpy sinc = sin(pi x)/(pi x), first zero at x=1

# ── data ───────────────────────────────────────────────────────────────
Omega = np.linspace(-pi, pi, 2000)
tri   = np.where(np.abs(Omega) <= B, 2 * (1 - np.abs(Omega) / B), 0.0)

t   = np.linspace(-14, 14, 3000)
g   = peak_t * sinc_safe(B * t / (2 * pi)) ** 2
n   = np.arange(-12, 13)
xn  = peak_t * sinc_safe(B * n / (2 * pi)) ** 2

C_f = 'crimson'
C_t = 'seagreen'

fig, (axf, axt) = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Inverse DTFT by Landmark Mapping  [Problem 31]',
             fontsize=14, fontweight='bold')

# ── LEFT: frequency triangle ───────────────────────────────────────────
axf.fill_between(Omega, tri, alpha=0.15, color=C_f, label='area = 2B')
axf.plot(Omega, tri, color=C_f, lw=2.5)
axf.axhline(0, color='k', lw=0.8); axf.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
axf.grid(alpha=0.3)
axf.set_title(r'Frequency:  $\Gamma(\omega)$  (one period)', fontsize=12, color=C_f)
axf.set_xlabel(r'$\Omega$', fontsize=11); axf.set_ylabel(r'$X(\Omega)$', fontsize=11)
axf.set_xlim(-pi, pi); axf.set_ylim(-0.3, 2.6)
axf.set_xticks([-pi, -B, 0, B, pi])
axf.set_xticklabels([r'$-\pi$', r'$-B$', r'$0$', r'$+B$', r'$+\pi$'], fontsize=10)

# landmark 1: band edge
axf.scatter([B], [0], s=110, facecolors='white', edgecolors=C_f, lw=2.2, zorder=6)
axf.annotate('LANDMARK 1\nband edge\n' + r'$\omega = B$' + f'\n(={B:.2f})',
             xy=(B, 0), xytext=(B + 0.15, 0.9), fontsize=9.5, color=C_f,
             ha='left', arrowprops=dict(arrowstyle='->', color=C_f, lw=1.5),
             bbox=dict(boxstyle='round', fc='white', ec=C_f, alpha=0.85))
# peak
axf.scatter([0], [2], s=90, color=C_f, zorder=6)
axf.annotate('peak = 2', xy=(0, 2), xytext=(-pi * 0.9, 2.2), fontsize=9.5, color=C_f)

# ── RIGHT: time sinc^2 ─────────────────────────────────────────────────
axt.plot(t, g, color=C_t, lw=2.2, alpha=0.55, label=r'$\gamma(t)$')
ml, sl, bl = axt.stem(n, xn, linefmt=C_t, markerfmt='o', basefmt='k-')
plt.setp(sl, linewidth=1.2, color=C_t, alpha=0.6)
plt.setp(ml, markersize=5, color=C_t)
axt.axhline(0, color='k', lw=0.8); axt.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
axt.grid(alpha=0.3)
axt.set_title(r'Time:  $x[n] = \frac{B}{\pi}\,\mathrm{sinc}^2(Bn/2\pi)$',
              fontsize=12, color=C_t)
axt.set_xlabel('n  (= t)', fontsize=11); axt.set_ylabel('value', fontsize=11)
axt.set_xlim(-14, 14); axt.set_ylim(-0.12, 0.62)
axt.set_xticks(range(-12, 13, 4))

# landmark 1 image: first zero
axt.scatter([first_zero], [0], s=110, facecolors='white', edgecolors=C_t, lw=2.2, zorder=6)
axt.annotate('LANDMARK 1\nfirst zero\n' + r'$t = 2\pi/B$' + f'\n(={first_zero:.0f})',
             xy=(first_zero, 0), xytext=(first_zero + 0.4, 0.30), fontsize=9.5, color=C_t,
             ha='left', arrowprops=dict(arrowstyle='->', color=C_t, lw=1.5),
             bbox=dict(boxstyle='round', fc='white', ec=C_t, alpha=0.85))
# landmark 2: peak = area/2pi
axt.scatter([0], [peak_t], s=90, color=C_t, zorder=6)
axt.annotate('LANDMARK 2\npeak = area/2' + r'$\pi$' + ' = B/' + r'$\pi$' + f'\n(={peak_t:.1f})',
             xy=(0, peak_t), xytext=(-13.5, 0.45), fontsize=9.5, color=C_t,
             ha='left', arrowprops=dict(arrowstyle='->', color=C_t, lw=1.5),
             bbox=dict(boxstyle='round', fc='white', ec=C_t, alpha=0.85))

# ── center reciprocal arrow ────────────────────────────────────────────
fig.text(0.5, 0.46, 'IDTFT', ha='center', fontsize=11, color='gray', style='italic')
fig.text(0.5, 0.40, r'$B \;\longleftrightarrow\; 2\pi/B$', ha='center',
         fontsize=12, color='darkorange', fontweight='bold')
fig.text(0.5, 0.34, '(÷2π, reciprocal)', ha='center', fontsize=9,
         color='darkorange', style='italic')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dtft_inverse_landmark.png',
            dpi=120, bbox_inches='tight')
print("Saved: dtft_inverse_landmark.png")
