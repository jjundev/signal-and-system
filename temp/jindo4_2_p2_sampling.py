import matplotlib.pyplot as plt
import numpy as np

# ---------- original trapezoidal spectrum X(f) ----------
# flat top = 10 for |f|<=10, linear roll-off to 0 at |f|=20
def trap(f):
    a = np.abs(f)
    return np.where(a <= 10, 10.0, np.where(a < 20, 20.0 - a, 0.0))

def base(f, aa, c):
    # anti-aliased base (cut at cutoff c) or raw trapezoid
    return np.where(np.abs(f) <= c, trap(f), 0.0) if aa else trap(f)

def sampled(f, fs, aa):
    c = fs / 2.0
    tot = np.zeros_like(f)
    for k in range(-6, 7):
        tot += base(f - k * fs, aa, c)
    return fs * tot

def recon(f, fs, aa):
    return np.where(np.abs(f) <= fs / 2.0, sampled(f, fs, aa) / fs, 0.0)

fL = np.linspace(-75, 75, 6000)
fR = np.linspace(-28, 28, 4000)

cases = [
    ("(a) $f_s=40$ Hz,  no anti-aliasing", 40, False, 400),
    ("(b) $f_s=30$ Hz,  WITH anti-aliasing", 30, True, 300),
    ("(c) $f_s=30$ Hz,  no anti-aliasing", 30, False, 300),
    ("(d) $f_s=20$ Hz,  WITH anti-aliasing", 20, True, 200),
]

fig, axes = plt.subplots(4, 2, figsize=(14, 15))
fig.suptitle(r'[2] Sampling / Aliasing / Reconstruction   '
             r'($X(f)$: trapezoid, peak 10, flat $|f|\leq10$, zero at $|f|=20$,  $f_{max}=20$ Hz)',
             fontsize=14, fontweight='bold')

for row, (title, fs, aa, pk) in enumerate(cases):
    axL, axR = axes[row, 0], axes[row, 1]

    # ----- LEFT: impulse-sampled spectrum -----
    # faint individual replicas to reveal overlap / tiling
    c = fs / 2.0
    for k in range(-3, 4):
        axL.plot(fL, fs * base(fL - k * fs, aa, c), color='gray',
                 linewidth=0.9, alpha=0.45)
    axL.plot(fL, sampled(fL, fs, aa), 'b-', linewidth=2.3)
    # reconstruction passband edges +/- fs/2
    axL.axvline(fs / 2, color='r', linestyle='--', linewidth=1.3, alpha=0.7)
    axL.axvline(-fs / 2, color='r', linestyle='--', linewidth=1.3, alpha=0.7)
    axL.text(fs / 2 + 1, pk * 0.08, r'$+\frac{f_s}{2}$', color='r', fontsize=11)
    axL.text(-fs / 2 - 8, pk * 0.08, r'$-\frac{f_s}{2}$', color='r', fontsize=11)
    axL.text(0.5, pk + 18, f'{pk}', color='b', fontsize=11, ha='center')

    axL.set_title(r'$\tilde{X}(f)$  ' + title, fontsize=11)
    axL.set_xlabel('f (Hz)'); axL.set_ylabel(r'$\tilde{X}(f)$')
    axL.set_xlim(-75, 75); axL.set_ylim(-30, pk + 70)
    axL.axhline(0, color='k', linewidth=0.5); axL.axvline(0, color='k', linewidth=0.5)
    axL.grid(alpha=0.3)

    # ----- RIGHT: reconstructed spectrum -----
    axR.plot(fR, recon(fR, fs, aa), 'b-', linewidth=2.5)
    # overlay the TRUE original trapezoid (target) faint green for comparison
    axR.plot(fR, trap(fR), color='green', linewidth=1.4, linestyle=':', alpha=0.8,
             label=r'true $X(f)$')
    axR.set_title(r'$\hat{X}(f)$  reconstructed (after $\times\,1/f_s$)', fontsize=11)
    axR.set_xlabel('f (Hz)'); axR.set_ylabel(r'$\hat{X}(f)$')
    axR.set_xlim(-28, 28); axR.set_ylim(-1.5, 12.5)
    axR.axhline(0, color='k', linewidth=0.5); axR.axvline(0, color='k', linewidth=0.5)
    for xv in [-20, -10, 10, 20, -fs/2, fs/2]:
        axR.axvline(xv, color='gray', linewidth=0.4, alpha=0.4)
    axR.grid(alpha=0.3)
    axR.legend(loc='upper right', fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.975])
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\jindo4_2_p2_sampling.png',
            dpi=120, bbox_inches='tight')
print("Saved: jindo4_2_p2_sampling.png")
