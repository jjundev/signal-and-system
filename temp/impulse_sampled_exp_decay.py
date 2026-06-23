import matplotlib.pyplot as plt
import numpy as np

T = 1.0  # sampling period

t = np.linspace(-1, 5, 1000)
x = np.where(t >= 0, np.exp(-t), 0)

n_arr = np.arange(0, 6)
samples = np.exp(-n_arr.astype(float))

fig, axes = plt.subplots(2, 1, figsize=(8, 8))

ax = axes[0]
ax.plot(t[t < 0], x[t < 0], 'b-', linewidth=2.5)
ax.plot(t[t >= 0], x[t >= 0], 'b-', linewidth=2.5)
ax.plot([0, 0], [0, 1], 'b--', linewidth=1.5, alpha=0.5)
ax.scatter([0], [1], color='blue', s=60, zorder=5)
ax.scatter([0], [0], facecolors='white', edgecolors='blue', s=60, zorder=5)
ax.set_title(r'$x(t) = e^{-t}u(t)$  (continuous-time signal)', fontsize=13)
ax.set_xlabel('t [s]')
ax.set_ylabel('value')
ax.set_xlim(-1, 5)
ax.set_ylim(-0.2, 1.3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

ax = axes[1]
ax.plot(t, x, 'b--', linewidth=1.2, alpha=0.4, label=r'$x(t)$ (envelope)')

for n, s in zip(n_arr, samples):
    ax.annotate('', xy=(float(n), s), xytext=(float(n), 0),
                arrowprops=dict(arrowstyle='->', color='red', lw=2.2))
    label = r'$e^{0}=1$' if n == 0 else fr'$e^{{-{n}}}$'
    ax.text(float(n) + 0.08, s + 0.04, label, color='red', fontsize=10)

ax.set_title(r'$\tilde{x}(t) = \sum_{n=0}^{\infty} e^{-n}\,\delta(t-n)$  (impulse-sampled signal, T=1s)',
             fontsize=13)
ax.set_xlabel('t [s]')
ax.set_ylabel('value')
ax.set_xlim(-1, 5)
ax.set_ylim(-0.2, 1.3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.legend(loc='upper right')

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\impulse_sampled_exp_decay.png',
            dpi=120, bbox_inches='tight')
print("Saved: impulse_sampled_exp_decay.png")
