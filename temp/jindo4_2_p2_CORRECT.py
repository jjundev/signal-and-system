import matplotlib.pyplot as plt
import numpy as np

# ---------- CORRECT spectrum X(f): trapezoid that goes NEGATIVE ----------
# flat top 10 for |f|<=10 ; slope -1 down to -10 at |f|=30 ; 0 beyond.
# => zero-crossing at |f|=20, band edge (last nonzero) at |f|=30  => f_max = 30 Hz
def X(f):
    a = np.abs(f)
    return np.where(a <= 10, 10.0, np.where(a <= 30, 20.0 - a, 0.0))

def base(f, aa, c):
    return np.where(np.abs(f) <= c, X(f), 0.0) if aa else X(f)

def sampled(f, fs, aa):
    c = fs / 2.0
    tot = np.zeros_like(f)
    for k in range(-8, 9):
        tot += base(f - k * fs, aa, c)
    return fs * tot

def recon(f, fs, aa):
    return np.where(np.abs(f) <= fs / 2.0, sampled(f, fs, aa) / fs, 0.0)

fL = np.linspace(-75, 75, 12001)   # fine grid so discontinuity needles show
fR = np.linspace(-32, 32, 8001)

cases = [
    ("(a) $f_s=40$,  no AA   (40 < Nyquist 60  ->  ALIASING)", 40, False, (-60, 460)),
    ("(b) $f_s=30$,  WITH AA   (band-limited to 15, no overlap)", 30, True, (-60, 360)),
    ("(c) $f_s=30$,  no AA   (ALIASING, neg. wings fold in)", 30, False, (-360, 360)),
    ("(d) $f_s=20$,  WITH AA   (band-limited to 10, no overlap)", 20, True, (-60, 260)),
]

fig, axes = plt.subplots(4, 2, figsize=(14, 15))
fig.suptitle(r'[2] CORRECTED — $X(f)$ trapezoid with NEGATIVE wings: flat 10 on $|f|\leq 10$, '
             r'$-10$ at $|f|=30$,  $f_{max}=30$ Hz  (Nyquist $=60$ Hz)',
             fontsize=13, fontweight='bold')

for row, (title, fs, aa, ylim) in enumerate(cases):
    axL, axR = axes[row, 0], axes[row, 1]
    c = fs / 2.0

    # LEFT: impulse-sampled spectrum  (faint replicas + bold net)
    for k in range(-3, 4):
        axL.plot(fL, fs * base(fL - k * fs, aa, c), color='gray', linewidth=0.8, alpha=0.40)
    axL.plot(fL, sampled(fL, fs, aa), 'b-', linewidth=2.2)
    axL.axvline(c, color='r', linestyle='--', linewidth=1.2, alpha=0.7)
    axL.axvline(-c, color='r', linestyle='--', linewidth=1.2, alpha=0.7)
    axL.text(c + 1, ylim[1] * 0.6, r'$+\frac{f_s}{2}$', color='r', fontsize=10)
    axL.text(-c - 9, ylim[1] * 0.6, r'$-\frac{f_s}{2}$', color='r', fontsize=10)
    axL.set_title(r'$\tilde{X}(f)$   ' + title, fontsize=10.5)
    axL.set_xlabel('f (Hz)'); axL.set_ylabel(r'$\tilde{X}(f)$')
    axL.set_xlim(-75, 75); axL.set_ylim(*ylim)
    axL.axhline(0, color='k', linewidth=0.5); axL.axvline(0, color='k', linewidth=0.5)
    axL.grid(alpha=0.3)

    # RIGHT: reconstructed spectrum (after x 1/fs) vs true X(f)
    axR.plot(fR, X(fR), color='green', linewidth=1.5, linestyle=':', alpha=0.85, label=r'true $X(f)$')
    axR.plot(fR, recon(fR, fs, aa), 'b-', linewidth=2.5, label=r'$\hat{X}(f)$ reconstructed')
    axR.set_title(r'$\hat{X}(f)$  reconstructed   vs   true $X(f)$', fontsize=10.5)
    axR.set_xlabel('f (Hz)'); axR.set_ylabel(r'$\hat{X}(f)$')
    axR.set_xlim(-32, 32); axR.set_ylim(-12, 13)
    axR.axhline(0, color='k', linewidth=0.5); axR.axvline(0, color='k', linewidth=0.5)
    for xv in [-30, -20, -10, 10, 20, 30, -c, c]:
        axR.axvline(xv, color='gray', linewidth=0.4, alpha=0.35)
    axR.grid(alpha=0.3); axR.legend(loc='lower right', fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.975])
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\jindo4_2_p2_CORRECT.png',
            dpi=120, bbox_inches='tight')
print("Saved: jindo4_2_p2_CORRECT.png")
