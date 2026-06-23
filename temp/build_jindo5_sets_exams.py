# -*- coding: utf-8 -*-
"""generated/진도고사5/ 기출-미러 연습(시험지) 3세트 생성 — 종합과제5 발췌.

설계: 실제 기출 '진도고사5'의 출제 범위 분포(3블록 구조)를 미러링.
  [1] 연속시간 LTI · ODE 시간응답(영입력/영상태·과도/정상) · 전달함수·극영점 · BIBO 안정성
  [2] 샘플링 · DTFT · DT-LTI 차분시스템 H(Ω) · DFT
  [3] DTFT 변조 · 제곱 · 곱 (anti-aliasing)
전 39문항을 3세트에 1회씩 분배(세트당 12~14문항). 원 번호 보존 → 해설 1:1 대응.

포맷: build_jonghap5_exams.py (= build_generated_exams.py V2, landscape A4,
표지+목차 / 소문항당 1p, 공통부 반복 / 추가 풀이공간 2장)을 그대로 재사용.
문항 텍스트: temp/problib_5.py, 그림: temp/figs_jonghap5/*.png.

산출물: generated/진도고사5/진도고사5_세트{1,2,3}_연습.pdf
의존성: reportlab
"""
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\Hyunjun\Desktop\현준대학\신호및시스템")
TEMP = ROOT / "temp"
sys.path.insert(0, str(TEMP))

# 검증된 V2 빌더 재사용 (스타일·FIGMAP·make_prob·_build_cover·_build_subpage·build_pdf)
import build_jonghap5_exams as B

# 출력 폴더만 교체 (build_pdf 는 호출 시점에 모듈 전역 OUT_DIR 를 읽음)
OUT = ROOT / "generated" / "진도고사5"
OUT.mkdir(parents=True, exist_ok=True)
B.OUT_DIR = OUT

# 표지(목차) 1페이지 보장 — 세트당 12~14문항이라 기본 여백이면 14문항 세트가
# 표지 2페이지로 넘침. 목차 행간·테마 간격·안내문 행간을 소폭 압축(세트2·3는
# 여백만 줄고 동일 1페이지 유지). build_jonghap5_exams 의 스타일 객체를 직접 조정.
B.S_TOC.leading = 13.5
B.S_TOC.fontSize = 10
B.S_THEME.spaceBefore = 4
B.S_THEME.leading = 13
B.S_NOTICE.leading = 11.5

# 기출 3블록 테마 라벨 (목차 헤더)
T1 = "[1] 연속시간 LTI · ODE 시간응답 · 전달함수·극영점 · BIBO 안정성"
T2 = "[2] 샘플링 · DTFT · DT-LTI 차분시스템 · DFT"
T3 = "[3] DTFT 변조 · 제곱 · 곱 (anti-aliasing)"

SETS = [
    {"out": "진도고사5_세트1_연습.pdf", "header": "진도고사 5 모의 — 세트 1",
     "subtitle": "1·2차 ODE 시간응답 / 전달함수 / BIBO·4차 안정성 / "
                 "샘플링·DT-LTI 차분시스템 / DTFT 변조",
     "items": [(T1, 1), (T1, 5), (T1, 6), (T1, 10), (T1, 13), (T1, 16),
               (T1, 21), (T1, 24), (T1, 25),
               (T2, 30), (T2, 37), (T2, 38), (T2, 39),
               (T3, 32)]},
    {"out": "진도고사5_세트2_연습.pdf", "header": "진도고사 5 모의 — 세트 2",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO·회로 / "
                 "역DTFT·DFT 정의·오차 / DTFT 제곱",
     "items": [(T1, 2), (T1, 7), (T1, 8), (T1, 11), (T1, 14), (T1, 18),
               (T1, 22), (T1, 23), (T1, 26),
               (T2, 31), (T2, 35), (T2, 36),
               (T3, 33)]},
    {"out": "진도고사5_세트3_연습.pdf", "header": "진도고사 5 모의 — 세트 3",
     "subtitle": "ODE 시간응답 / 전달함수·회로 / BIBO 조건·극효과 / "
                 "DTFT 동기·정의 / DTFT 곱",
     "items": [(T1, 3), (T1, 4), (T1, 9), (T1, 12), (T1, 15), (T1, 17),
               (T1, 19), (T1, 20), (T1, 27),
               (T2, 28), (T2, 29),
               (T3, 34)]},
]


def main():
    # 필요한 그림이 모두 준비됐는지 확인
    missing = [f for (f, *_r) in B.FIGMAP.values() if not (B.FIG_DIR / f).exists()]
    if missing:
        raise SystemExit(f"[ERROR] 누락된 그림: {missing} (먼저 crop_figs.py 실행)")

    # 전 39문항이 정확히 1회씩 분배됐는지 검증
    used = [num for v in SETS for _, num in v["items"]]
    assert sorted(used) == list(range(1, 40)), \
        f"문항 분배 오류: {sorted(used)}"

    for v in SETS:
        out, n_pages, total = B.build_pdf(v)
        print(f"Generated: {out.name}  ({n_pages}p, {total}점, 문항 {len(v['items'])}개)")


if __name__ == "__main__":
    main()
