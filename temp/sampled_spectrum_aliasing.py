import matplotlib.pyplot as plt
import numpy as np

B = 20.0  # bandwidth in Hz

def tri(f, center, B=B, h=1.0):
    return np.maximum(h * (1 - np.abs(f - center) / B), 0)

f = np.linspace(-150, 150, 8000)

fig, axes = plt.subplots(3, 1, figsize=(12, 11))

# ------- (1) Original X(f) -------
ax = axes[0]
X0 = tri(f, 0)
ax.fill_between(f, 0, X0, color='blue', alpha=0.3)
ax.plot(f, X0, 'b-', linewidth=2.5)
ax.axvline(20, color='gray', linestyle=':', linewidth=1)
ax.axvline(-20, color='gray', linestyle=':', linewidth=1)
ax.text(0, 1.08, '1', ha='center', fontsize=11, color='blue')
ax.text(20, -0.12, '20', ha='center', fontsize=10)
ax.text(-20, -0.12, '-20', ha='center', fontsize=10)
ax.set_title(r'(1)  Original spectrum $X(f)$ : triangle, bandlimited to $B$=20 Hz',
             fontsize=13)
ax.set_xlabel('f [Hz]')
ax.set_ylabel(r'$X(f)$')
ax.set_xlim(-150, 150)
ax.set_ylim(-0.2, 1.4)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

# ------- (2) Fs = 30 Hz : aliasing -------
ax = axes[1]
Fs1 = 30
n_range1 = range(-5, 6)
total1 = np.zeros_like(f)
for n in n_range1:
    replica = tri(f, n * Fs1)
    total1 += replica
    if n == 0:
        ax.fill_between(f, 0, replica, color='blue', alpha=0.25,
                        label='original replica (n=0)')
    else:
        lbl = 'shifted replicas' if n == 1 else None
        ax.fill_between(f, 0, replica, color='orange', alpha=0.25, label=lbl)

ax.plot(f, total1, 'purple', linewidth=2.5, label=r'$\tilde{X}(f)$ (sum)')

# highlight aliasing overlap region (between original and first replica)
# original covers [-20, 20], replica at +30 covers [10, 50] -> overlap [10, 20]
ax.axvspan(10, 20, color='red', alpha=0.15)
ax.axvspan(-20, -10, color='red', alpha=0.15)
ax.text(15, 1.18, 'aliasing\n(overlap)', ha='center', fontsize=10, color='red',
        fontweight='bold')
ax.text(-15, 1.18, 'aliasing\n(overlap)', ha='center', fontsize=10, color='red',
        fontweight='bold')

for n in n_range1:
    ax.axvline(n * Fs1, color='gray', linestyle=':', linewidth=0.7)
    if -120 <= n * Fs1 <= 120 and n != 0:
        ax.text(n * Fs1, -0.18, f'{n*Fs1}', ha='center', fontsize=9, color='gray')
ax.text(0, -0.18, '0', ha='center', fontsize=9, color='gray')

ax.set_title(r'(2)  $\tilde{X}(f)$ with $F_s$=30 Hz  $<$  $2B$=40 Hz  $\Rightarrow$  ALIASING',
             fontsize=13, color='darkred')
ax.set_xlabel('f [Hz]')
ax.set_ylabel(r'$\tilde{X}(f)$  (shape)')
ax.set_xlim(-150, 150)
ax.set_ylim(-0.3, 1.5)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(loc='upper right', fontsize=9)

# ------- (3) Fs = 60 Hz : no aliasing -------
ax = axes[2]
Fs2 = 60
n_range2 = range(-2, 3)
total2 = np.zeros_like(f)
for n in n_range2:
    replica = tri(f, n * Fs2)
    total2 += replica
    if n == 0:
        ax.fill_between(f, 0, replica, color='blue', alpha=0.25,
                        label='original replica (n=0)')
    else:
        lbl = 'shifted replicas' if n == 1 else None
        ax.fill_between(f, 0, replica, color='green', alpha=0.25, label=lbl)

ax.plot(f, total2, 'purple', linewidth=2.5, label=r'$\tilde{X}(f)$ (sum)')

# gap between original and first replica: original ends at 20, replica starts at 40
ax.axvspan(20, 40, color='lightgreen', alpha=0.3)
ax.axvspan(-40, -20, color='lightgreen', alpha=0.3)
ax.text(30, 0.55, 'gap = 20 Hz\n(no overlap)', ha='center', fontsize=10,
        color='darkgreen', fontweight='bold')
ax.text(-30, 0.55, 'gap = 20 Hz\n(no overlap)', ha='center', fontsize=10,
        color='darkgreen', fontweight='bold')

for n in n_range2:
    ax.axvline(n * Fs2, color='gray', linestyle=':', linewidth=0.7)
    if -120 <= n * Fs2 <= 120 and n != 0:
        ax.text(n * Fs2, -0.18, f'{n*Fs2}', ha='center', fontsize=9, color='gray')
ax.text(0, -0.18, '0', ha='center', fontsize=9, color='gray')

ax.set_title(r'(3)  $\tilde{X}(f)$ with $F_s$=60 Hz  $>$  $2B$=40 Hz  $\Rightarrow$  NO ALIASING (recoverable)',
             fontsize=13, color='darkgreen')
ax.set_xlabel('f [Hz]')
ax.set_ylabel(r'$\tilde{X}(f)$  (shape)')
ax.set_xlim(-150, 150)
ax.set_ylim(-0.3, 1.5)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(loc='upper right', fontsize=9)

plt.suptitle(r'Sampled-Signal Spectrum  $\tilde{X}(f) = \frac{1}{T_s}\sum_n X(f - nF_s)$',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\sampled_spectrum_aliasing.png',
            dpi=120, bbox_inches='tight')
print("Saved: sampled_spectrum_aliasing.png")
