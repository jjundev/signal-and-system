import matplotlib.pyplot as plt
import numpy as np

f = np.linspace(-37, 37, 4000)

# ACTUAL spectrum: trapezoid, zero beyond |f|=20
def Xreal(f):
    a = np.abs(f)
    return np.where(a <= 10, 10.0, np.where(a <= 20, 20.0 - a, 0.0))

# slope extension line y = 20-|f| (the construction line that reaches -10 at |f|=30)
def ext(f):
    return 20.0 - np.abs(f)

fig, ax = plt.subplots(figsize=(10, 6))

# actual spectrum (solid blue) -- only the part above/at zero, |f|<=20
ax.plot(f, Xreal(f), 'b-', linewidth=3, label=r'actual $X(f)$  (zero for $|f|>20$)')

# construction extension (dashed red) in 20<|f|<=30, going down to -10
fe_pos = np.linspace(20, 30, 200)
fe_neg = np.linspace(-30, -20, 200)
ax.plot(fe_pos, ext(fe_pos), 'r--', linewidth=1.8, alpha=0.8,
        label='slope extended to $-10$ at $|f|=30$  (drawing guide, NOT signal)')
ax.plot(fe_neg, ext(fe_neg), 'r--', linewidth=1.8, alpha=0.8)
# vertical guide lines at +/-30 down to -10 (mimic original figure's red box)
ax.plot([30, 30], [0, -10], 'r--', linewidth=1.2, alpha=0.6)
ax.plot([-30, -30], [0, -10], 'r--', linewidth=1.2, alpha=0.6)
ax.plot([-30, 30], [-10, -10], 'r--', linewidth=1.2, alpha=0.6)

# zero-crossing (true band edge) markers
ax.scatter([-20, 20], [0, 0], color='blue', s=90, zorder=6)
ax.scatter([-30, 30], [-10, -10], facecolors='white', edgecolors='red', s=70, zorder=6)

# annotations
ax.annotate(r'true band edge $f_{max}=20$',
            xy=(20, 0), xytext=(22, 4.2), fontsize=11, color='blue',
            arrowprops=dict(arrowstyle='->', color='blue'))
ax.annotate('this is NOT the band edge\n(just where the guide line hits $-10$)',
            xy=(30, -10), xytext=(8, -8.5), fontsize=10, color='red',
            arrowprops=dict(arrowstyle='->', color='red'))
ax.text(0, 11, r'bandwidth $= 20$ Hz   $\Rightarrow$   Nyquist rate $=40$ Hz',
        ha='center', fontsize=12, fontweight='bold', color='black')

ax.set_title(r'$X(f)$ band edge: $\pm20$ Hz, not $\pm30$ Hz', fontsize=13)
ax.set_xlabel('f (Hz)')
ax.set_ylabel(r'$X(f)$')
ax.set_xlim(-37, 37)
ax.set_ylim(-12, 13)
ax.set_xticks([-30, -20, -10, 0, 10, 20, 30])
ax.axhline(0, color='k', linewidth=0.6)
ax.axvline(0, color='k', linewidth=0.6)
ax.grid(alpha=0.3)
ax.legend(loc='lower right', fontsize=9)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\jindo4_2_bandwidth_clarify.png',
            dpi=120, bbox_inches='tight')
print("Saved: jindo4_2_bandwidth_clarify.png")
