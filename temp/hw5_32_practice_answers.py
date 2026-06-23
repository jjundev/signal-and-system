import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec

def Xtri(Omega, B, peak=2.0):
    Om = (Omega + np.pi) % (2.0 * np.pi) - np.pi
    return np.where(np.abs(Om) <= B, peak * (1.0 - np.abs(Om) / B), 0.0)

def Ycos(Omega, Om0, B):
    return 0.5 * (Xtri(Omega - Om0, B) + Xtri(Omega + Om0, B))

def Ysin_im(Omega, Om0, B):
    # Y = (1/2j)[X(Ω-Ω0) - X(Ω+Ω0)] ; plot the imaginary part value (1/2)[X(Ω+Ω0)-X(Ω-Ω0)]
    # Im{Y} = -(1/2)[X(Ω-Ω0) - X(Ω+Ω0)] ; we plot Im{Y(Ω)}
    return -0.5 * (Xtri(Omega - Om0, B) - Xtri(Omega + Om0, B))

pi = np.pi

def style(ax, ymax, ymin=-0.12, ticks=None, labels=None):
    ax.axhline(0, color='k', linewidth=0.6)
    ax.axvline(0, color='k', linewidth=0.6)
    ax.grid(alpha=0.2)
    ax.set_ylim(ymin, ymax)
    if ticks is not None:
        ax.set_xticks(ticks); ax.set_xticklabels(labels, fontsize=8)

T1 = [-pi, -pi/2, 0, pi/2, pi]
T1l = [r'$-\pi$', r'$-\frac{\pi}{2}$', '0', r'$\frac{\pi}{2}$', r'$\pi$']

fig = plt.figure(figsize=(16, 14))
gs = GridSpec(4, 3, figure=fig, hspace=0.55, wspace=0.28)
fig.suptitle('Practice Problems — Answer Key  ($Y(\\Omega)=\\frac{1}{2}[X(\\Omega-\\Omega_0)+X(\\Omega+\\Omega_0)]$, X: triangular peak 2, zeros $\\pm B$)',
             fontsize=14, fontweight='bold', y=0.965)

Om = np.linspace(-2.1*pi, 2.1*pi, 16000)

def plot_case(ax, Om0, B, title, clr, aliased, ymax=1.6, span=1.4):
    Omx = np.linspace(-span*pi, span*pi, 12000)
    r = 0.5*Xtri(Omx-Om0, B); l = 0.5*Xtri(Omx+Om0, B); Y = r+l
    ax.plot(Omx, r, '--', color='gray', linewidth=0.9, alpha=0.65)
    ax.plot(Omx, l, '--', color='gray', linewidth=0.9, alpha=0.65)
    ax.fill_between(Omx, 0, Y, where=(Y>1e-6), color=clr, alpha=0.16)
    ax.plot(Omx, Y, '-', color=clr, linewidth=2.6)
    ax.set_xlim(-span*pi, span*pi)
    style(ax, ymax, ticks=T1, labels=T1l)
    tag = ' [ALIASED]' if aliased else ' [OK]'
    tc = 'crimson' if aliased else 'forestgreen'
    ax.set_title(title+tag, fontsize=10.5, color=tc, fontweight='bold', loc='left', pad=3)
    return Y

# ---- Problem 1 (B=pi/3) ----
B = pi/3
ax = fig.add_subplot(gs[0,0]); plot_case(ax, pi/6, B, r'P1(a) $\Omega_0=\pi/6$', 'crimson', True)
ax.set_yticks([0,0.5,1]); ax.text(0.02,0.93,'trapezoid H=1\nflat $\\pm\\pi/6$, zero $\\pm\\pi/2$',
    transform=ax.transAxes, fontsize=8, va='top', color='crimson')
ax = fig.add_subplot(gs[0,1]); plot_case(ax, pi/2, B, r'P1(b) $\Omega_0=\pi/2$', 'royalblue', False)
ax.set_yticks([0,0.5,1]); ax.text(0.02,0.93,'two triangles\npeak 1 at $\\pm\\pi/2$',
    transform=ax.transAxes, fontsize=8, va='top', color='royalblue')
ax = fig.add_subplot(gs[0,2]); plot_case(ax, 5*pi/6, B, r'P1(c) $\Omega_0=5\pi/6$', 'crimson', True, span=1.7)
ax.set_yticks([0,0.5,1]); ax.text(0.02,0.93,'trapezoid H=1 at $\\pm\\pi$\nflat $[5\\pi/6,7\\pi/6]$',
    transform=ax.transAxes, fontsize=8, va='top', color='crimson')

# ---- Problem 2 (B=pi/2, Om0=pi/6) tall trapezoid ----
ax = fig.add_subplot(gs[1,0]); B=pi/2
plot_case(ax, pi/6, B, r'P2 $\Omega_0=\pi/6$ (tall trap.)', 'darkviolet', True, ymax=1.7)
ax.set_yticks([0, 2/3, 1, 4/3]); ax.set_yticklabels(['0','2/3','1','4/3'], fontsize=8)
ax.axhline(4/3, color='darkviolet', ls=':', lw=0.8, alpha=0.6)
ax.axhline(1, color='gray', ls=':', lw=0.7, alpha=0.5)
ax.text(0.02,0.95,'H=4/3 (>1!)\nflat $\\pm\\pi/6$, kink $\\pm\\pi/3$ (2/3)\nzero $\\pm2\\pi/3$',
    transform=ax.transAxes, fontsize=8, va='top', color='darkviolet')

# ---- Problem 3 (B=pi/2, Om0=3pi/8) camel ----
ax = fig.add_subplot(gs[1,1])
plot_case(ax, 3*pi/8, pi/2, r'P3 $\Omega_0=3\pi/8$ (camel)', 'darkorange', True, ymax=1.4)
ax.set_yticks([0,0.5,1]); ax.text(0.02,0.95,'humps 1 at $\\pm3\\pi/8$\nplateau 1/2 on $\\pm\\pi/8$\nzero $\\pm7\\pi/8$',
    transform=ax.transAxes, fontsize=8, va='top', color='darkorange')

# ---- Problem 4 (B=2pi/3, Om0=pi/2) double aliasing ----
ax = fig.add_subplot(gs[1,2])
B=2*pi/3; Om0=pi/2
Omx = np.linspace(-2.1*pi, 2.1*pi, 16000)
r=0.5*Xtri(Omx-Om0,B); l=0.5*Xtri(Omx+Om0,B); Y=r+l
ax.plot(Omx, r, '--', color='gray', lw=0.8, alpha=0.6); ax.plot(Omx, l,'--',color='gray',lw=0.8,alpha=0.6)
ax.fill_between(Omx,0,Y,where=(Y>1e-6),color='crimson',alpha=0.14)
ax.plot(Omx, Y, '-', color='crimson', lw=2.6)
for c in [-pi,0,pi]: ax.axvline(c, color='purple', ls='--', lw=0.7, alpha=0.4)
ax.set_xlim(-2.1*pi,2.1*pi); style(ax,1.6,
    ticks=[-2*pi,-pi,0,pi,2*pi], labels=[r'$-2\pi$',r'$-\pi$','0',r'$\pi$',r'$2\pi$'])
ax.set_yticks([0,0.5,1]); ax.set_title('P4 $\\Omega_0=\\pi/2, B=2\\pi/3$ [DOUBLE ALIAS]',
    fontsize=10, color='crimson', fontweight='bold', loc='left', pad=3)
ax.text(0.02,0.95,'overlap at 0 AND $\\pm\\pi$', transform=ax.transAxes, fontsize=8, va='top', color='purple')

# ---- Problem 5 (B=pi/4) no-alias range bar ----
ax = fig.add_subplot(gs[2,:])
ax.axis('off')
ax.set_xlim(0, pi); ax.set_ylim(-1, 1.6)
# number line
ax.annotate('', xy=(pi+0.05,0), xytext=(-0.05,0), arrowprops=dict(arrowstyle='->', lw=1.5, color='k'))
for xv, lab in [(0,'0'),(pi/4,r'$\pi/4=B$'),(pi/2,r'$\pi/2$'),(3*pi/4,r'$3\pi/4=\pi-B$'),(pi,r'$\pi$')]:
    ax.plot([xv,xv],[-0.08,0.08],'k-',lw=1.2); ax.text(xv,-0.28,lab,ha='center',fontsize=11)
# safe zone
ax.add_patch(plt.Rectangle((pi/4,-0.15),pi/2,0.3, color='forestgreen', alpha=0.3))
ax.plot([pi/4,3*pi/4],[0,0],'-',color='forestgreen',lw=6, solid_capstyle='butt')
ax.scatter([pi/4,3*pi/4],[0,0],color='forestgreen',s=80,zorder=5)
ax.text(pi/2, 0.45, r'NO aliasing:  $\pi/4 \leq \Omega_0 \leq 3\pi/4$', ha='center',
        fontsize=13, color='forestgreen', fontweight='bold')
# aliased zones
ax.annotate('aliased\n(center, $\\Omega_0<B$)', xy=(pi/8,0), xytext=(pi/8,0.9),
    ha='center', fontsize=9.5, color='crimson', arrowprops=dict(arrowstyle='->',color='crimson',lw=1.2))
ax.annotate('aliased\n(edge, $\\Omega_0+B>\\pi$)', xy=(7*pi/8,0), xytext=(7*pi/8,0.9),
    ha='center', fontsize=9.5, color='crimson', arrowprops=dict(arrowstyle='->',color='crimson',lw=1.2))
ax.set_title('P5  $B=\\pi/4$:  range of $\\Omega_0$ with NO aliasing  (intersection of two conditions)',
    fontsize=11.5, fontweight='bold', loc='left', color='forestgreen')

# ---- Problem 6 (sin vs cos comparison) ----
B=pi/2; Om0=pi/6
Omx = np.linspace(-1.4*pi,1.4*pi,12000)
Yc = Ycos(Omx, Om0, B)
Ys = Ysin_im(Omx, Om0, B)   # imaginary part of Y for sin
ax = fig.add_subplot(gs[3,0])
ax.plot(Omx, Yc, '-', color='crimson', lw=2.6)
ax.fill_between(Omx,0,Yc,where=(Yc>1e-6),color='crimson',alpha=0.15)
ax.set_xlim(-1.4*pi,1.4*pi); style(ax,1.6,ticks=T1,labels=T1l); ax.set_yticks([0,1,4/3]); ax.set_yticklabels(['0','1','4/3'],fontsize=8)
ax.set_title('P6  cos: Real, EVEN  (adds)', fontsize=10.5, color='crimson', fontweight='bold', loc='left')

ax = fig.add_subplot(gs[3,1])
ax.plot(Omx, Ys, '-', color='teal', lw=2.6)
ax.fill_between(Omx,0,Ys,where=(Ys>0),color='teal',alpha=0.15)
ax.fill_between(Omx,0,Ys,where=(Ys<0),color='teal',alpha=0.15)
ax.set_xlim(-1.4*pi,1.4*pi); style(ax,1.2,ymin=-1.2,ticks=T1,labels=T1l)
ax.set_title('P6  sin: Imag, ODD  (subtracts)', fontsize=10.5, color='teal', fontweight='bold', loc='left')
ax.text(0.02,0.95,'cancels at $\\Omega=0$\nbut SAME overlap region\n→ SAME alias condition',
    transform=ax.transAxes, fontsize=8.3, va='top', color='teal')

ax = fig.add_subplot(gs[3,2]); ax.axis('off')
ax.text(0.5,0.5,
    'P6 summary\n\n'
    r'$Y_{\cos}=\frac{1}{2}[X(\Omega-\Omega_0)+X(\Omega+\Omega_0)]$' + '\n\n'
    r'$Y_{\sin}=\frac{1}{2j}[X(\Omega-\Omega_0)-X(\Omega+\Omega_0)]$' + '\n\n'
    'Copy POSITIONS & WIDTHS identical\n'
    '→ overlap (=aliasing) condition\nIDENTICAL:\n'
    r'$\Omega_0\geq B$  and  $\Omega_0+B\leq\pi$' + '\n\n'
    'Only the shape INSIDE overlap\ndiffers (add vs subtract).',
    ha='center', va='center', fontsize=10.5,
    bbox=dict(boxstyle='round,pad=0.8', fc='#F0FFFF', ec='teal', lw=1.8))

plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\hw5_32_practice_answers.png',
            dpi=120, bbox_inches='tight')
print("Saved: hw5_32_practice_answers.png")
