import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-3, 3, 1000)

u = np.where(t >= 0, 1, 0)
const_half = np.full_like(t, 0.5)
half_sgn = 0.5 * np.sign(t)
sum_check = const_half + half_sgn

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle(r'$u(t) = \frac{1}{2} + \frac{1}{2}\mathrm{sgn}(t)$  Decomposition',
             fontsize=15, fontweight='bold')

ax = axes[0, 0]
ax.plot(t[t < 0], u[t < 0], 'b-', linewidth=2.5)
ax.plot(t[t >= 0], u[t >= 0], 'b-', linewidth=2.5)
ax.plot([0, 0], [0, 1], 'b--', linewidth=1.5, alpha=0.5)
ax.scatter([0], [1], color='blue', s=60, zorder=5)
ax.scatter([0], [0], facecolors='white', edgecolors='blue', s=60, zorder=5)
ax.set_title(r'$u(t)$  - Unit Step', fontsize=13)
ax.set_xlabel('t'); ax.set_ylabel('value')
ax.set_ylim(-1, 1.5); ax.set_xlim(-3, 3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

ax = axes[0, 1]
ax.plot(t, const_half, 'g-', linewidth=2.5)
ax.set_title(r'Constant  $\frac{1}{2}$  (DC component)', fontsize=13)
ax.set_xlabel('t'); ax.set_ylabel('value')
ax.set_ylim(-1, 1.5); ax.set_xlim(-3, 3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

ax = axes[1, 0]
ax.plot(t[t < 0], half_sgn[t < 0], 'r-', linewidth=2.5)
ax.plot(t[t > 0], half_sgn[t > 0], 'r-', linewidth=2.5)
ax.plot([0, 0], [-0.5, 0.5], 'r--', linewidth=1.5, alpha=0.5)
ax.scatter([0], [0], color='red', s=60, zorder=5)
ax.set_title(r'$\frac{1}{2}\mathrm{sgn}(t)$  (odd component)', fontsize=13)
ax.set_xlabel('t'); ax.set_ylabel('value')
ax.set_ylim(-1, 1.5); ax.set_xlim(-3, 3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

ax = axes[1, 1]
ax.plot(t[t < 0], sum_check[t < 0], 'purple', linewidth=2.5)
ax.plot(t[t > 0], sum_check[t > 0], 'purple', linewidth=2.5)
ax.plot([0, 0], [0, 1], 'purple', linestyle='--', linewidth=1.5, alpha=0.5)
ax.scatter([0], [1], color='purple', s=60, zorder=5)
ax.scatter([0], [0], facecolors='white', edgecolors='purple', s=60, zorder=5)
ax.set_title(r'Sum: $\frac{1}{2} + \frac{1}{2}\mathrm{sgn}(t) = u(t)$  ✓', fontsize=13)
ax.set_xlabel('t'); ax.set_ylabel('value')
ax.set_ylim(-1, 1.5); ax.set_xlim(-3, 3)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\u_decomposition.png',
            dpi=120, bbox_inches='tight')
print("Saved: u_decomposition.png")
