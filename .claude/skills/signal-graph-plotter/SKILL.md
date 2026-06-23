---
name: signal-graph-plotter
description: 신호및시스템 강의 자료(시간/주파수 영역 신호, 임펄스 응답, FT 변환 쌍, 분해도, 보드 플롯 등)를 matplotlib PNG로 시각화한다. 생성된 .py 스크립트와 .png는 temp/ 폴더에 저장된다. 사용자가 "그려줘", "그래프로", "시각화", "plot", "PNG로", "이미지로" 등으로 직접 요청할 때뿐만 아니라, 문제 풀이/개념 설명 응답 중 그래프가 이해에 결정적으로 도움이 되는 경우에도 자발적으로 발동한다.
---

# Signal Graph Plotter

신호및시스템 코스에서 신호/시스템 개념을 matplotlib PNG로 시각화하는 skill. 일관된 스타일과 저장 규칙을 강제하여, 매 응답마다 동일한 품질의 그래프를 생성한다.

## When to use

**발동 조건 (둘 중 하나 충족):**

### (A) 명시적 요청
사용자가 다음 키워드로 시각화를 직접 요청한 경우:
- "그려줘", "그래프로", "그래프 그려", "시각화", "plot", "PNG로", "이미지로", "그림으로"

### (B) 자발적 발동 (proactive)
사용자가 문제 풀이 또는 개념 설명을 요청했고, 다음 중 하나에 해당하면 **그래프 없이 답하지 말고 이 skill을 사용한다**:

- 신호 파형 자체가 답의 핵심인 경우 (예: "x(t)를 그리시오", "이 시스템의 응답은?")
- 시간/주파수 영역에서의 형태 변화를 비교해야 할 때 (시간 영역 신호 ↔ FT, shifting/scaling 효과 등)
- 두 개 이상의 신호를 비교하거나 분해하여 합산 검증해야 할 때
- 보드 플롯·극영점도·임펄스 응답·컨볼루션 결과처럼 본질적으로 그림으로만 명료한 개념
- 사용자가 직전 응답을 못 알아듣거나 "더 쉽게", "직관적으로" 등을 요청해 시각 보조가 필요한 경우

**자발적 발동 시 행동 지침:**
- 그래프를 그리기 전에 한 줄로 의도를 알린다: *"~를 그래프로 보여드리는 게 더 명확할 것 같아 PNG로 만들어 드리겠습니다."*
- 텍스트 답변과 그래프를 모두 제공한다 (그래프만 던지지 않기)

## When NOT to use

- 사용자가 명시적으로 "표로만", "수식만", "글로만" 답해달라고 한 경우
- 강의 PDF의 원본 그림을 그대로 보여달라는 요청 → Read 도구로 PDF를 직접 표시
- 그래프가 핵심이 아니고 단순 수식 변형/속성 나열로 충분한 경우 (예: FT 속성 표 정리)
- 단순 yes/no 답변, 정의 한 줄 설명

## Workflow

### 1. 신호 분석
- 정의역 (시간 또는 주파수 범위)
- 치역 (진폭 범위)
- 주요 특징: 점프 위치, 진동수, 감쇠율, 주기, 임펄스 위치 등
- 비교/분해가 필요한지 → 서브플롯 레이아웃 결정

### 2. temp 폴더 확인
```bash
mkdir -p "C:/Users/Hyunjun/Desktop/현준대학/신호및시스템/temp"
```
이미 존재하면 건너뛴다.

### 3. Python 스크립트 작성
- 경로: `C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\{descriptive_snake_case}.py`
- 파일명은 영문 snake_case로 신호의 본질을 표현 (예: `unit_step.py`, `ft_pair_rect.py`, `bode_plot_lpf.py`)
- 아래 **Style conventions**를 모두 준수
- 아래 **Templates** 중 가까운 것을 골라 적응

### 4. 스크립트 실행
```bash
python "C:/Users/Hyunjun/Desktop/현준대학/신호및시스템/temp/{name}.py"
```
- 출력에 `Saved: {name}.png` 가 나오는지 확인
- `ModuleNotFoundError: No module named 'matplotlib'` 발생 시 → `pip install matplotlib numpy --quiet` 후 재실행

### 5. 검증 및 제시
- `Read` 도구로 PNG를 열어 시각 확인 (축, 마커, 점프 표현이 올바른지)
- 응답에 마크다운 링크로 포함: `[name.png](temp/name.png)`
- 그래프의 핵심 포인트를 표로 요약

## Style conventions (필수 준수)

### 저장
- **경로**: 항상 `C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\` (raw string `r'...'` 사용 — 백슬래시 이스케이프 회피)
- **DPI**: `dpi=120`
- **여백**: `bbox_inches='tight'`
- 마지막에 `print(f"Saved: {filename}")` 출력

### Figure 크기
| 레이아웃 | figsize |
|----------|---------|
| 단일 (1×1) | `(8, 5)` |
| 비교 (1×2) | `(12, 4)` |
| 비교 (2×1) | `(8, 8)` |
| 분해 (2×2) | `(12, 8)` |
| 4개 비교 (1×4) | `(16, 4)` |

### 점프 표현 (계단·sgn·구간 함수)
- **정의된 값**: 채워진 원 — `ax.scatter([x0], [y_def], color=C, s=60, zorder=5)`
- **정의되지 않은 값**: 빈 원 — `ax.scatter([x0], [y_undef], facecolors='white', edgecolors=C, s=60, zorder=5)`
- **점프 크기**: 수직 점선 — `ax.plot([x0, x0], [y_low, y_high], color=C, linestyle='--', linewidth=1.5, alpha=0.5)`
- **양쪽 선분 분리**: `ax.plot(t[t < x0], y[t < x0], ...)` 와 `ax.plot(t[t >= x0], y[t >= x0], ...)` 로 분할 plot

### 임펄스 δ(t)
- 선이 아닌 **화살표**로 표시: `ax.annotate('', xy=(t0, A), xytext=(t0, 0), arrowprops=dict(arrowstyle='->', color=C, lw=2))`
- 화살표 위에 `(A)` 라벨로 면적(weight) 표기

### 축
```python
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)
ax.set_xlim(...)  # 명시적으로 지정 (자동 스케일 의존 금지)
ax.set_ylim(...)
```

### 라벨
- **제목**: LaTeX raw string 사용 — `ax.set_title(r'$u(t)$ - Unit Step', fontsize=13)`
- **축 라벨**: 시간영역 → `xlabel('t')`, 주파수영역 → `xlabel(r'$\omega$')` 또는 `xlabel('f')`
- **공통 ylabel**: `'value'` 또는 `'amplitude'`
- 차트 내 모든 텍스트는 **영어** (matplotlib 한글 폰트 이슈 회피)

### 색상 (분해도일 때)
| 의미 | 색상 |
|------|------|
| 원본 신호 | `'b'` (파랑) |
| DC 성분 | `'g'` (초록) |
| 홀함수 성분 | `'r'` (빨강) |
| 합산 결과 (검증) | `'purple'` |
| 보조선·점선 | `'k'` 또는 `'gray'` |

단일 신호 시각화일 때는 파랑 기본 사용.

### 선 두께
- 주신호: `linewidth=2.5`
- 보조선 (axhline, axvline): `linewidth=0.5`
- 점선: `linewidth=1.5, alpha=0.5`

### 주기 신호
- 최소 **2~3 주기**가 보이도록 x축 범위 설정

## Templates

### Template A: 단일 시간영역 신호

```python
import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-3, 3, 1000)
y = np.where(t >= 0, 1, 0)  # 예: u(t)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(t[t < 0], y[t < 0], 'b-', linewidth=2.5)
ax.plot(t[t >= 0], y[t >= 0], 'b-', linewidth=2.5)
ax.plot([0, 0], [0, 1], 'b--', linewidth=1.5, alpha=0.5)
ax.scatter([0], [1], color='blue', s=60, zorder=5)
ax.scatter([0], [0], facecolors='white', edgecolors='blue', s=60, zorder=5)

ax.set_title(r'$u(t)$ - Unit Step', fontsize=13)
ax.set_xlabel('t')
ax.set_ylabel('value')
ax.set_xlim(-3, 3)
ax.set_ylim(-0.5, 1.5)
ax.axhline(0, color='k', linewidth=0.5)
ax.axvline(0, color='k', linewidth=0.5)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\unit_step.png',
            dpi=120, bbox_inches='tight')
print("Saved: unit_step.png")
```

### Template B: 분해도 (2×2 서브플롯)

```python
import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-3, 3, 1000)
# 4개 신호 정의: 원본, 성분1, 성분2, 합산검증

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle(r'$x(t) = x_1(t) + x_2(t)$ Decomposition', fontsize=15, fontweight='bold')

# axes[0,0]: 원본 (파랑)
# axes[0,1]: 성분 1 (초록)
# axes[1,0]: 성분 2 (빨강)
# axes[1,1]: 합산 검증 (보라)
# ... 각 서브플롯에 점프 마커, axhline/axvline, grid 적용

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\decomposition.png',
            dpi=120, bbox_inches='tight')
print("Saved: decomposition.png")
```

### Template C: FT pair (시간 ↔ 주파수, 1×2)

```python
import matplotlib.pyplot as plt
import numpy as np

# 시간영역
t = np.linspace(-2, 2, 1000)
T = 1.0
x = np.where(np.abs(t) <= T/2, 1.0, 0.0)  # rect

# 주파수영역
f = np.linspace(-5, 5, 1000)
X = T * np.sinc(f * T)  # T*sinc(fT)

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(t, x, 'b-', linewidth=2.5)
axes[0].set_title(r'$x(t) = \mathrm{rect}(t/T)$', fontsize=13)
axes[0].set_xlabel('t'); axes[0].set_ylabel('value')
axes[0].set_xlim(-2, 2); axes[0].set_ylim(-0.3, 1.3)
axes[0].axhline(0, color='k', linewidth=0.5)
axes[0].axvline(0, color='k', linewidth=0.5)
axes[0].grid(alpha=0.3)

axes[1].plot(f, X, 'b-', linewidth=2.5)
axes[1].set_title(r'$X(f) = T\,\mathrm{sinc}(fT)$', fontsize=13)
axes[1].set_xlabel('f'); axes[1].set_ylabel('value')
axes[1].set_xlim(-5, 5); axes[1].set_ylim(-0.3, 1.2)
axes[1].axhline(0, color='k', linewidth=0.5)
axes[1].axvline(0, color='k', linewidth=0.5)
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig(r'C:\Users\Hyunjun\Desktop\현준대학\신호및시스템\temp\ft_pair_rect.png',
            dpi=120, bbox_inches='tight')
print("Saved: ft_pair_rect.png")
```

## Output format

생성 후 사용자에게 다음 구조로 응답:

```markdown
## {그래프 제목}

**파일 위치**: [{name}.png](temp/{name}.png)

### 그래프 구성
| 항목 | 설명 |
|------|------|
| ... | ... |

### 핵심 포인트
- 포인트 1
- 포인트 2

(선택) 변형/심화 그래프 제안: "shift된 버전도 그릴까요?"
```

## Notes

- **파일명 충돌**: 같은 이름이 이미 있으면 덮어쓴다. 사용자가 보존을 명시한 경우에만 `_v2` 같은 suffix 추가.
- **matplotlib 미설치**: 첫 실행에서 `ModuleNotFoundError` 발생 시 자동으로 `pip install matplotlib numpy --quiet` 실행.
- **한글 깨짐**: 차트 내부 텍스트는 영어로만. 사용자 응답 본문은 한국어 OK.
- **여러 신호 비교**: 가로로 나열하면 잘릴 수 있으므로 세로 배치(2×1, 4×1) 또는 정사각 배치(2×2) 우선.
- **메모리**: 이 skill은 `feedback_temp_folder.md` 메모리와 동일한 규칙(temp/ 저장)을 강제 적용한다.
