# 진도고사4 [2]-(b) : fs = 40 Hz 임펄스 샘플링, 복사본이 겹쳐 aliasing 발생.
# 겹친(aliased) 스펙트럼을 "빠르고 정확하게" 그리는 방법을 시각화.
#
# 원본 스펙트럼(역추적):  X(f) = 15 - |f|  ,  |f| <= 30,  그 밖은 0
#   - 꼭짓값 +15 (f=0), 0교차 +-15, 띠 끝 +-30 에서 -15 -> 0 으로 점프
#   - 해설의 모든 수치와 일치:  fs*15 = 900(60) / 600(40) / 450(30)
#                              X(20)=-5 -> -200,  X(30)=-15 -> -900
# 샘플 스펙트럼 규약(시험지와 동일):  Xt(f) = fs * sum_k X(f - k*fs)

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

fs = 40.0
B  = 30.0      # 원본 스펙트럼이 0이 아닌 최고 주파수 (대역폭)

def X(f):                       # 원본 (per-unit) - 부호 있는 삼각형
    d = np.abs(f)
    return np.where(d <= B, 15.0 - d, 0.0)

def Xrep(f, k):                 # k번째 복사본 (x fs 안 한 상태)
    return X(f - k * fs)

def Xtilde(f, K=4):             # 샘플 스펙트럼  Xt(f) = fs * sum X(f-k fs)
    return fs * sum(X(f - k * fs) for k in range(-K, K + 1))

# ---------- 수치 검증: 꺾인점에서 합 ----------
print("f      Xt/fs    Xt(x40)")
for ff in [0, 5, 9.999, 10.001, 15, 20, 25, 29.999, 30.001, 35, 40]:
    print(f"{ff:7.3f}  {Xtilde(ff)/fs:7.3f}  {Xtilde(ff):8.1f}")

# ======================================================================
fig, axes = plt.subplots(3, 1, figsize=(12, 14))
f = np.linspace(-65, 65, 26001)

# ---------- (A) 원본 스펙트럼 ----------
ax = axes[0]
xf = X(f)
ax.fill_between(f, 0, xf, where=(np.abs(f) <= B), color='steelblue', alpha=0.25)
ax.plot(f, xf, color='steelblue', lw=2.5)
for s in (+1, -1):              # 점프 표시 (+-30 에서 -15 -> 0)
    ax.plot([s*B, s*B], [-15, 0], color='steelblue', lw=2.5, ls=(0, (1, 1)))
    ax.plot(s*B, -15, 'o', color='steelblue', ms=6, mfc='steelblue')   # 닫힘
    ax.plot(s*B,   0, 'o', color='steelblue', ms=6, mfc='white')        # 열림
for (px, py, t) in [(0, 15, '(0, +15)'), (15, 0, '+-15: 0교차'),
                    (30, -15, '+-30: -15 -> 0 점프')]:
    ax.annotate(t, (px, py), (px+2, py+1.5), fontsize=10, color='navy')
ax.set_title('(A) 원본 스펙트럼  X(f) = 15 - |f|,  |f| <= 30   (꼭짓 +15, 끝 -15에서 0으로 점프)',
             fontsize=13)
ax.axhline(0, color='k', lw=.6); ax.axvline(0, color='k', lw=.6)
ax.set_xlim(-65, 65); ax.set_ylim(-20, 20); ax.grid(alpha=.3)
ax.set_xlabel('f [Hz]'); ax.set_ylabel('X(f)')
ax.text(-63, 16, '대역폭 B = 30Hz -> Nyquist fs > 60.\nfs=40 < 60  =>  복사본이 겹침(aliasing)',
        fontsize=10, color='darkred', va='top')

# ---------- (B) 방법: 복사본을 깔고 겹치는 구간에서 세로로 더한다 ----------
ax = axes[1]
colors = {-1: 'darkorange', 0: 'steelblue', 1: 'seagreen', 2: 'orange'}
for k in (-1, 0, 1, 2):
    yk = fs * Xrep(f, k)
    ax.plot(f, yk, ls='--', lw=1.6, color=colors.get(k, 'gray'),
            label=f'복사본 k={k} (중심 {int(k*fs)})')
for (a, b) in [(10, 30), (-30, -10)]:       # 겹침 구간 음영
    ax.axvspan(a, b, color='red', alpha=.10)
ax.plot(f, Xtilde(f), color='purple', lw=2.8, label='합  Xt(f) = fs * sum X(f-k*fs)')
for x0 in [0, 10, 30, 40, -10, -30, -40]:    # 꺾인점 세로 가이드
    ax.axvline(x0, color='gray', ls=':', lw=.6)
ax.annotate('기울기 -1 과 +1 이 상쇄\n=> 합이 평평 (-400)',
            (20, -400), (24, -250), fontsize=10, color='red',
            arrowprops=dict(arrowstyle='->', color='red'))
ax.set_title('(B) 방법  (1)복사본 배치(중심 0,+-40)  (2)겹침구간 세로 합 - 직선+직선=직선, 꺾인점만 계산',
             fontsize=12.5)
ax.axhline(0, color='k', lw=.6); ax.axvline(0, color='k', lw=.6)
ax.set_xlim(-55, 55); ax.set_ylim(-680, 680); ax.grid(alpha=.3)
ax.set_xlabel('f [Hz]'); ax.set_ylabel('x fs (=40)')
ax.legend(loc='upper right', fontsize=8.5)

# ---------- (C) 결과: aliased Xt(f) 와 복원 Xhat(f) ----------
ax = axes[2]
ax.plot(f, Xtilde(f), color='purple', lw=2.6, label='Xt(f) (샘플 스펙트럼)')
mask = np.abs(f) <= fs/2                      # 복원: |f| <= fs/2 = 20 (LPF gain 1)
ax.plot(f[mask], Xtilde(f[mask]), color='crimson', lw=3.4,
        label='Xhat(f) 복원 (|f| <= fs/2 = 20)')
ax.axvspan(-fs/2, fs/2, color='gold', alpha=.12)
for s in (+1, -1):
    ax.axvline(s*fs/2, color='goldenrod', ls='--', lw=1.2)
for (px, py, t) in [(0, 600, '600'), (10, 200, '200'), (10, -400, '-400'),
                    (20, -400, '-400'), (30, -400, '-400'), (40, 600, '600'),
                    (-10, 200, '200'), (-20, -400, '-400')]:
    ax.plot(px, py, 'k.', ms=6)
    ax.annotate(t, (px, py), (px+0.6, py + (35 if py >= 0 else -70)), fontsize=9.5)
ax.annotate('접는 주파수 fs/2 = 20\n(여기 값 = -400)', (20, -400), (26, -180),
            fontsize=10, color='goldenrod',
            arrowprops=dict(arrowstyle='->', color='goldenrod'))
ax.set_title('(C) 결과: aliased Xt(f) - 600->200 직선, +-10에서 -400 점프, [10,30] 평평,  복원은 |f|<=20만',
             fontsize=12)
ax.axhline(0, color='k', lw=.6); ax.axvline(0, color='k', lw=.6)
ax.set_xlim(-65, 65); ax.set_ylim(-680, 680); ax.grid(alpha=.3)
ax.set_xlabel('f [Hz]'); ax.set_ylabel('x fs (=40)')
ax.legend(loc='upper right', fontsize=9)

plt.suptitle('진도고사4 [2]-(b)  fs=40Hz 에일리어싱: 겹친 스펙트럼을 빠르게 그리는 법',
             fontsize=15, fontweight='bold', y=1.005)
plt.tight_layout()
out = r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\jindo4_p2b_aliasing.png'
plt.savefig(out, dpi=120, bbox_inches='tight')
print('Saved:', out)
