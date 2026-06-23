import matplotlib.pyplot as plt
import numpy as np

# ===== Time domain: u(t) =====
t = np.linspace(-3, 3, 1000)
u = np.where(t >= 0, 1.0, 0.0)

# ===== Frequency domain =====
# U(jw) = pi*delta(w) + 1/(jw)
# Magnitude: |U(jw)| = 1/|w|  (plus impulse at w=0 of weight pi)
# Phase: arg(U(jw)) = -pi/2 for w>0, +pi/2 for w<0
w = np.linspace(-6, 6, 2000)
w_safe = np.where(np.abs(w) < 1e-3, np.nan, w)  # avoid divide-by-zero
mag = 1.0 / np.abs(w_safe)
phase = np.where(w > 0, -np.pi/2, np.pi/2)
phase = np.where(np.abs(w) < 1e-3, np.nan, phase)

fig = plt.figure(figsize=(14, 9))

# --- (1) Time domain u(t) ---
ax1 = plt.subplot(2, 2, 1)
ax1.plot(t[t < 0], u[t < 0], 'b-', linewidth=2.5)
ax1.plot(t[t >= 0], u[t >= 0], 'b-', linewidth=2.5)
ax1.plot([0, 0], [0, 1], 'b--', linewidth=1.5, alpha=0.5)
ax1.scatter([0], [1], color='blue', s=60, zorder=5)
ax1.scatter([0], [0], facecolors='white', edgecolors='blue', s=60, zorder=5)
ax1.set_title(r'Time Domain: $u(t)$', fontsize=13, fontweight='bold')
ax1.set_xlabel('t')
ax1.set_ylabel('value')
ax1.set_xlim(-3, 3)
ax1.set_ylim(-0.3, 1.5)
ax1.axhline(0, color='k', linewidth=0.5)
ax1.axvline(0, color='k', linewidth=0.5)
ax1.grid(alpha=0.3)
ax1.text(1.3, 1.15, r'$u(t) = \frac{1}{2} + \frac{1}{2}\,\mathrm{sgn}(t)$',
         fontsize=12, color='darkblue',
         bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

# --- (2) FT formula box ---
ax2 = plt.subplot(2, 2, 2)
ax2.axis('off')
ax2.set_title('Fourier Transform', fontsize=13, fontweight='bold')
ax2.text(0.5, 0.75,
         r'$U(j\omega) = \pi\,\delta(\omega) + \dfrac{1}{j\omega}$',
         fontsize=20, ha='center', va='center',
         bbox=dict(boxstyle='round', facecolor='lightyellow',
                   edgecolor='darkblue', linewidth=2))
ax2.text(0.5, 0.40,
         r'$|U(j\omega)| = \dfrac{1}{|\omega|}\;+\;\pi\,\delta(\omega)$',
         fontsize=14, ha='center', va='center', color='darkgreen')
ax2.text(0.5, 0.20,
         r'$\angle U(j\omega) = -\pi/2$  for $\omega>0$',
         fontsize=13, ha='center', va='center', color='darkred')
ax2.text(0.5, 0.08,
         r'$\angle U(j\omega) = +\pi/2$  for $\omega<0$',
         fontsize=13, ha='center', va='center', color='darkred')
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 1)

# --- (3) Magnitude spectrum |U(jw)| ---
ax3 = plt.subplot(2, 2, 3)
ax3.plot(w, mag, 'g-', linewidth=2.5, label=r'$1/|\omega|$')
# Impulse at w=0 representing pi*delta(w)
ax3.annotate('', xy=(0, 4.5), xytext=(0, 0),
             arrowprops=dict(arrowstyle='->', color='red', lw=2.5))
ax3.text(0.25, 4.3, r'$\pi\,\delta(\omega)$', fontsize=13, color='red',
         fontweight='bold')
ax3.set_title(r'Magnitude Spectrum $|U(j\omega)|$', fontsize=13, fontweight='bold')
ax3.set_xlabel(r'$\omega$')
ax3.set_ylabel(r'$|U(j\omega)|$')
ax3.set_xlim(-6, 6)
ax3.set_ylim(-0.3, 5.2)
ax3.axhline(0, color='k', linewidth=0.5)
ax3.axvline(0, color='k', linewidth=0.5)
ax3.grid(alpha=0.3)
ax3.legend(loc='upper right', fontsize=11)

# --- (4) Phase spectrum arg U(jw) ---
ax4 = plt.subplot(2, 2, 4)
w_neg = w[w < -1e-3]
w_pos = w[w > 1e-3]
ax4.plot(w_neg, np.full_like(w_neg, np.pi/2), 'r-', linewidth=2.5)
ax4.plot(w_pos, np.full_like(w_pos, -np.pi/2), 'r-', linewidth=2.5)
# Jump at w=0
ax4.plot([0, 0], [-np.pi/2, np.pi/2], 'r--', linewidth=1.5, alpha=0.5)
ax4.scatter([0], [np.pi/2], facecolors='white', edgecolors='red', s=60, zorder=5)
ax4.scatter([0], [-np.pi/2], facecolors='white', edgecolors='red', s=60, zorder=5)

ax4.set_title(r'Phase Spectrum $\angle U(j\omega)$', fontsize=13, fontweight='bold')
ax4.set_xlabel(r'$\omega$')
ax4.set_ylabel('phase [rad]')
ax4.set_xlim(-6, 6)
ax4.set_ylim(-np.pi, np.pi)
ax4.axhline(0, color='k', linewidth=0.5)
ax4.axvline(0, color='k', linewidth=0.5)
ax4.set_yticks([-np.pi/2, 0, np.pi/2])
ax4.set_yticklabels([r'$-\pi/2$', '0', r'$+\pi/2$'])
ax4.grid(alpha=0.3)

plt.suptitle(r'Fourier Transform of Unit Step: $u(t) \;\longleftrightarrow\; \pi\delta(\omega) + 1/(j\omega)$',
             fontsize=15, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\ft_unit_step.png',
            dpi=120, bbox_inches='tight')
print("Saved: ft_unit_step.png")
