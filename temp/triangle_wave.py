import matplotlib.pyplot as plt
import numpy as np

T = 2.0
A = 1.0
t = np.linspace(-3.5, 3.5, 2000)

phase = ((t + T/2) % T) - T/2
y = A * (1 - 2 * np.abs(phase) / (T/2))

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(t, y, 'b-', linewidth=2.5)

peaks_t = np.arange(-2, 3, T)
ax.scatter(peaks_t, np.full_like(peaks_t, A, dtype=float), color='blue', s=60, zorder=5)
troughs_t = np.arange(-3, 4, T)
ax.scatter(troughs_t, np.full_like(troughs_t, -A, dtype=float), color='blue', s=60, zorder=5)

ax.set_title(r'Triangle Wave  ($T=2$,  peak $A=1$)', fontsize=13)
ax.set_xlabel('t')
ax.set_ylabel('value')
ax.set_xlim(-3.5, 3.5)
ax.set_ylim(-1.5, 1.5)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

ax.annotate('', xy=(2, -1.25), xytext=(0, -1.25),
            arrowprops=dict(arrowstyle='<->', color='gray', lw=1.2))
ax.text(1, -1.4, 'T = 2', ha='center', va='top', fontsize=11, color='gray')

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\triangle_wave.png',
            dpi=120, bbox_inches='tight')
print("Saved: triangle_wave.png")
