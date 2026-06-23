import matplotlib.pyplot as plt
import numpy as np

pi = np.pi
B = pi / 2  # half-bandwidth from figure

# --- Helpers ---
def periodic_triangle(omega, B, peak=2):
    """Periodic triangle DTFT (period 2pi), half-bw B"""
    y = np.zeros_like(omega)
    for k in range(-4, 5):
        c = 2 * pi * k
        y += np.maximum(0, peak * (1 - np.abs(omega - c) / B))
    return y

def sinc2(t, Bp):
    """(Bp/pi)*sinc^2(Bp*t/(2pi)) — inverse DTFT of triangle"""
    arg = Bp * t / (2 * pi)
    with np.errstate(divide='ignore', invalid='ignore'):
        s = np.where(arg == 0, 1.0, np.sin(pi * arg) / (pi * arg))
    return (Bp / pi) * s**2

# --- Data ---
omega_c = np.linspace(-3*pi, 3*pi, 4000)
omega_g = np.linspace(-pi - 0.01, pi + 0.01, 2000)
t_cont  = np.linspace(-30, 30, 3000)
n_disc  = np.arange(-20, 21)

X_omega  = periodic_triangle(omega_c, B)
rect_win = np.where(np.abs(omega_g) <= pi, 1.0, 0.0)
Gamma    = np.where(np.abs(omega_g) <= B, 2*(1 - np.abs(omega_g)/B), 0.0)
gamma_t  = sinc2(t_cont, B)
x_n      = sinc2(n_disc.astype(float), B)

# ── Figure ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(4, 1, figsize=(11, 14))
fig.suptitle('Inverse DTFT of Triangle Spectrum  [Problem 31]\n'
             r'$X(\Omega)$  --[x Pi]-->  $\Gamma(\omega)$  --[F-inv]-->  $\gamma(t)$  --[t=n]-->  $x[n]$',
             fontsize=13, fontweight='bold', y=1.01)

xt3 = [-3*pi, -2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi, 3*pi]
xl3 = [r'$-3\pi$', r'$-2\pi$', r'$-\pi$', r'$-\pi/2$', r'$0$',
       r'$+\pi/2$', r'$+\pi$', r'$+2\pi$', r'$+3\pi$']

# ── Panel 1: X(Ω) periodic ──────────────────────────────────────────────
ax = axes[0]
ax.plot(omega_c, X_omega, color='steelblue', lw=2.5)
ax.fill_between(omega_c, X_omega, alpha=0.15, color='steelblue')
ax.axvspan(-pi, pi, alpha=0.08, color='gold', label=r'one period $[-\pi,\pi]$')
ax.axhline(0, color='k', lw=0.8)
ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
for v in [-3*pi,-2*pi,-pi,-pi/2,pi/2,pi,2*pi,3*pi]:
    ax.axvline(v, color='gray', lw=0.4, ls=':', alpha=0.5)
ax.set_title(r'① $X(\Omega)$ — Periodic DTFT spectrum (period $2\pi$, half-bw $B=\pi/2$, peak $= 2$)',
             fontsize=11)
ax.set_ylabel(r'$X(\Omega)$'); ax.set_xlim(-3*pi, 3*pi); ax.set_ylim(-0.3, 2.6)
ax.set_xticks(xt3); ax.set_xticklabels(xl3, fontsize=9)
ax.legend(loc='upper right', fontsize=9); ax.grid(alpha=0.3)
ax.annotate('2π-periodic\n→ same shape repeats', xy=(2*pi, 1.5),
            xytext=(2*pi+0.3, 0.7), fontsize=8.5, color='steelblue',
            arrowprops=dict(arrowstyle='->', color='steelblue', lw=1))

# ── Panel 2: Γ(ω) = X·Π, show rect overlay ─────────────────────────────
ax = axes[1]
# draw X(Ω) faded in [-pi, pi]
X_g = periodic_triangle(omega_g, B)
ax.plot(omega_g, X_g, color='steelblue', lw=1.5, alpha=0.3, label=r'$X(\Omega)$ (faded)')
# rect window
ax.step(omega_g, rect_win * 2.2, color='orange', lw=1.8, where='mid',
        label=r'$\Pi(\omega/2\pi)$ window', linestyle='--')
# extracted Γ
ax.plot(omega_g, Gamma, color='crimson', lw=2.5, label=r'$\Gamma(\omega) = X \cdot \Pi$')
ax.fill_between(omega_g, Gamma, alpha=0.18, color='crimson')
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
for v in [-pi, -B, B, pi]:
    ax.axvline(v, color='gray', lw=0.5, ls=':', alpha=0.6)
ax.set_title(r'② $\Gamma(\omega) = X(\Omega)\cdot\Pi(\omega/2\pi)$ — Extract one period [-π, π]',
             fontsize=11)
ax.set_ylabel(r'$\Gamma(\omega)$'); ax.set_xlim(-pi-0.2, pi+0.2); ax.set_ylim(-0.3, 2.6)
xt2 = [-pi, -B, 0, B, pi]
xl2 = [r'$-\pi$', r'$-B{=}-\pi/2$', r'$0$', r'$B{=}\pi/2$', r'$\pi$']
ax.set_xticks(xt2); ax.set_xticklabels(xl2, fontsize=9)
ax.legend(loc='upper right', fontsize=9); ax.grid(alpha=0.3)
ax.annotate(r"$4\pi B' = 2B \Rightarrow B' = \frac{1}{4}$",
            xy=(0, 2), xytext=(0.5, 1.3), fontsize=9.5, color='crimson',
            arrowprops=dict(arrowstyle='->', color='crimson', lw=1.2))

# ── Panel 3: γ(t) continuous ────────────────────────────────────────────
ax = axes[2]
ax.plot(t_cont, gamma_t, color='seagreen', lw=2.5, label=r"$\gamma(t) = \frac{1}{2}\mathrm{sinc}^2(t/4)$")
ax.fill_between(t_cont, gamma_t, alpha=0.12, color='seagreen')
ax.scatter(n_disc, x_n, color='crimson', s=40, zorder=5,
           label=r'$x[n] = \gamma(n)$ (samples)', alpha=0.85)
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.set_title(r'③ $\gamma(t) = \mathcal{F}^{-1}\{\Gamma\} = \frac{1}{2}\mathrm{sinc}^2(t/4)$'
             r'  and  $x[n] = \gamma(t)|_{t=n}$ (red dots)',
             fontsize=11)
ax.set_ylabel(r'$\gamma(t)$'); ax.set_xlim(-25, 25); ax.set_ylim(-0.08, 0.58)
ax.legend(loc='upper right', fontsize=9); ax.grid(alpha=0.3)

# ── Panel 4: x[n] stem plot ─────────────────────────────────────────────
ax = axes[3]
markerline, stemlines, baseline = ax.stem(n_disc, x_n, linefmt='crimson',
                                           markerfmt='o', basefmt='k-')
plt.setp(stemlines, linewidth=1.4, color='crimson', alpha=0.7)
plt.setp(markerline, markersize=6, color='crimson')
ax.axhline(0, color='k', lw=0.8); ax.axvline(0, color='k', lw=0.5, ls='--', alpha=0.4)
ax.set_title(r'④ $x[n] = \frac{1}{2}\mathrm{sinc}^2(n/4)$ — Final answer (stem)',
             fontsize=11)
ax.set_xlabel(r'$n$'); ax.set_ylabel(r'$x[n]$')
ax.set_xlim(-21, 21); ax.set_ylim(-0.08, 0.58)
ax.set_xticks(range(-20, 21, 4)); ax.grid(alpha=0.3)
ax.annotate(r'$x[0] = \frac{1}{2}$ (peak)', xy=(0, 0.5), xytext=(4, 0.42),
            fontsize=9, color='crimson',
            arrowprops=dict(arrowstyle='->', color='crimson', lw=1.2))

plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\dtft_inverse_31.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print("Saved: dtft_inverse_31.png")
