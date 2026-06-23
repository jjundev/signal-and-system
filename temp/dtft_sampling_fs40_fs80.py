import matplotlib.pyplot as plt
import numpy as np

pi = np.pi

# Digital frequency axis Omega (rad/sample), show 2 periods to reveal 2*pi periodicity
W = np.linspace(-2*pi, 2*pi, 6000)

# --- (a) fs = 40 Hz = 2B : critically sampled -> replicas touch -> flat constant 40 ---
X1 = np.full_like(W, 40.0)

# --- (b) fs = 80 Hz > 2B : oversampled -> rect height 80 for |Omega|<=pi/2 per period ---
def wrap(w):
    return (w + pi) % (2*pi) - pi      # wrap into (-pi, pi]
Wmod = wrap(W)
X2 = np.where(np.abs(Wmod) <= pi/2, 80.0, 0.0)

fig, axes = plt.subplots(2, 1, figsize=(8, 8))

xticks = [-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi]
xticklabels = [r'$-2\pi$', r'$-\pi$', r'$-\pi/2$', '0', r'$\pi/2$', r'$\pi$', r'$2\pi$']

# ===== (a) flat =====
ax = axes[0]
ax.fill_between(W, 0, X1, color='b', alpha=0.15)
ax.plot(W, X1, 'b-', linewidth=2.5)
ax.set_title(r'(a) $f_s$ = 40 Hz (= 2B): replicas TOUCH -> FLAT    $X_1(\Omega)$ = 40',
             fontsize=12)
ax.set_xlabel(r'$\Omega$ (rad/sample)')
ax.set_ylabel(r'$X_1(\Omega)$')
ax.set_xlim(-2*pi, 2*pi)
ax.set_ylim(-8, 105)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.set_xticks(xticks); ax.set_xticklabels(xticklabels)
ax.grid(alpha=0.3)
ax.text(0.25, 43, '40', color='b', fontsize=12, fontweight='bold')
for xv in [-pi, pi]:
    ax.axvline(xv, color='gray', linestyle='--', linewidth=1.2, alpha=0.6)
ax.annotate(r'fundamental period:  $-\pi$  to  $\pi$', xy=(0, 95), ha='center',
            fontsize=9, color='dimgray')

# ===== (b) rect with gaps =====
ax = axes[1]
ax.fill_between(W, 0, X2, color='b', alpha=0.15)
ax.plot(W, X2, 'b-', linewidth=2.5)
ax.set_title(r'(b) $f_s$ = 80 Hz (> 2B): replicas SEPARATED -> GAPS    '
             r'$X_2(\Omega)$ = 80,  $|\Omega|$ <= $\pi/2$', fontsize=12)
ax.set_xlabel(r'$\Omega$ (rad/sample)')
ax.set_ylabel(r'$X_2(\Omega)$')
ax.set_xlim(-2*pi, 2*pi)
ax.set_ylim(-16, 105)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.set_xticks(xticks); ax.set_xticklabels(xticklabels)
ax.grid(alpha=0.3)
ax.text(0.0, 84, '80', color='b', fontsize=12, fontweight='bold', ha='center')
for xv in [-pi, pi]:
    ax.axvline(xv, color='gray', linestyle='--', linewidth=1.2, alpha=0.6)
ax.annotate('gap (0)', xy=(0.75*pi, 4), xytext=(0.75*pi, 38), ha='center',
            fontsize=9, color='red',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.3))

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dtft_sampling_fs40_fs80.png',
            dpi=120, bbox_inches='tight')
print("Saved: dtft_sampling_fs40_fs80.png")
