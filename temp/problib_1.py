# -*- coding: utf-8 -*-
# 종합과제1 (Homework 1) — Problems [1]–[19]
# Schema: PROBLEMS[n] = {"title", "intro", "subs": [[label, text], ...]}
# 마크업: <sub>/<sup> 첨자, ASCII '/' 분수, ASCII '*' 합성곱. 리터럴 '<'는 &lt;.

PROBLEMS = {
    1: {
        "title": "신호(signal)·시스템(system)의 정의",
        "intro": "",
        "subs": [
            ["", "State what are “the signal” and “the system”, respectively."],
        ],
    },
    2: {
        "title": "전기신호 사용의 공학적 장점",
        "intro": "",
        "subs": [
            ["", "List the advantages of using electric signals from an engineering perspective."],
        ],
    },
    3: {
        "title": "복소수 z의 기본량 평가",
        "intro": "Evaluate the following quantities for a complex number z = -2e<sup>-jπ/3</sup>.",
        "subs": [
            ["(a)", "Re{z}"],
            ["(b)", "Im{z}"],
            ["(c)", "|z|"],
            ["(d)", "∠z"],
            ["(e)", "z<sup>*</sup>  (the conjugate of z)"],
        ],
    },
    4: {
        "title": "Euler형 두 복소수의 사칙연산 (직교형 경유)",
        "intro": ("Given z<sub>1</sub> = 2e<sup>-jπ/3</sup> and z<sub>2</sub> = √2 e<sup>jπ/4</sup>, "
                  "evaluate the following quantities using rectangular-form operations and represent "
                  "them in Euler’s form."),
        "subs": [
            ["(a)", "z<sub>1</sub> + z<sub>2</sub>"],
            ["(b)", "z<sub>1</sub> - z<sub>2</sub>"],
            ["(c)", "z<sub>1</sub> z<sub>2</sub>"],
            ["(d)", "z<sub>1</sub> / z<sub>2</sub>"],
        ],
    },
    5: {
        "title": "직교형 두 복소수의 사칙연산 → Euler형",
        "intro": ("Given z<sub>1</sub> = 1 - j2 and z<sub>2</sub> = -2 + j, evaluate the following "
                  "quantities and represent them in Euler’s form. "
                  "(Hint: If needed, use tan<sup>-1</sup>x + tan<sup>-1</sup>y = "
                  "tan<sup>-1</sup>[(x+y)/(1-xy)].)"),
        "subs": [
            ["(a)", "z<sub>1</sub> + z<sub>2</sub>"],
            ["(b)", "z<sub>1</sub> - z<sub>2</sub>"],
            ["(c)", "z<sub>1</sub> z<sub>2</sub>"],
            ["(d)", "z<sub>1</sub> / z<sub>2</sub>"],
        ],
    },
    6: {
        "title": "연속시간(CT)·이산시간(DT) 신호의 정의",
        "intro": "",
        "subs": [
            ["", "State what are “the continuous-time (CT) signal” and "
                 "“the discrete-time (DT) signal”, respectively."],
        ],
    },
    7: {
        "title": "CT 신호와 대응 DT 신호의 관계",
        "intro": "",
        "subs": [
            ["", "State the relation between a continuous-time (CT) signal and the corresponding "
                 "discrete-time (DT) signal."],
        ],
    },
    8: {
        "title": "시스템 수학적 모델의 역할",
        "intro": "",
        "subs": [
            ["", "State the role of the mathematical model of a system."],
        ],
    },
    9: {
        "title": "시스템의 시간영역 모델링 기법",
        "intro": "",
        "subs": [
            ["", "List the time-domain modelling methods for a system."],
        ],
    },
    10: {
        "title": "에너지·평균전력 및 신호 분류",
        "intro": ("Evaluate the energy and the average power of the following signals. And then, "
                  "determine whether each is an energy-type signal or a power-type signal."),
        "subs": [
            ["(a)", "x<sub>1</sub>(t) = e<sup>-|t|</sup>"],
            ["(b)", "x<sub>2</sub>(t) = cos 2πt"],
            ["(c)", "x<sub>3</sub>(t) = e<sup>-|t|</sup> cos 2πt"],
        ],
    },
    11: {
        "title": "신호 변환(반전·이동·스케일링) 스케치",
        "intro": "Given x(t) shown in the figure, sketch the following signals.",
        "subs": [
            ["(a)", "y<sub>1</sub>(t) = x(-t)"],
            ["(b)", "y<sub>2</sub>(t) = x(t) - x(-t)"],
            ["(c)", "y<sub>3</sub>(t) = y<sub>2</sub>(t-4)"],
            ["(d)", "y<sub>4</sub>(t) = y<sub>2</sub>(2t)"],
            ["(e)", "y<sub>5</sub>(t) = y<sub>2</sub>(2t-2)"],
            ["(f)", "y<sub>6</sub>(t) = y<sub>2</sub>(t/2 - 4)"],
        ],
    },
    12: {
        "title": "직사각 펄스·DT 수열 스케치",
        "intro": "Sketch the following signals.",
        "subs": [
            ["(a)", "y<sub>1</sub>(t) = 2∏((t-1)/2)"],
            ["(b)", "y<sub>2</sub>(t) = y<sub>1</sub>(t) + (4-t)[u(t-2) - u(t-4)]"],
            ["(c)", "y<sub>3</sub>[n] = y<sub>2</sub>(t)|<sub>t=n/4</sub>"],
            ["(d)", "y<sub>4</sub>[n] = y<sub>3</sub>[2n]"],
            ["(e)", "y<sub>5</sub>[n] = y<sub>3</sub>[n+8]"],
        ],
    },
    13: {
        "title": "구간별 정의 신호(CT·DT) 스케치",
        "intro": "Sketch the following signals.",
        "subs": [
            ["(a)", "y<sub>1</sub>(t) = { 1 for -2≤t&lt;-1;  -t for -1≤t&lt;1;  -1 for 1≤t&lt;2;  0 otherwise }"],
            ["(b)", "y<sub>2</sub>(t) = -y<sub>1</sub>(-t/2)"],
            ["(c)", "y<sub>3</sub>[n] = { 4 for -8≤n&lt;-4;  -n for -4≤n&lt;4;  -4 for 4≤n&lt;9;  0 otherwise }"],
            ["(d)", "y<sub>4</sub>[n] = y<sub>3</sub>[-2n]"],
        ],
    },
    14: {
        "title": "합성 신호의 스케치·DT 표본화·에너지",
        "intro": ("Given x(t) = u(t + 1/2) · [(1 - 4t<sup>2</sup>) u(1 - 2t) + 2 cos(πt) ∏(t - 1)], "
                  "answer the following questions.  (u(t): the unit step function;  "
                  "∏(t): the rectangular pulse function with the duration of 1 sec.)  "
                  "[주의: 주요 지점의 수치들이 기재되지 않으면 감점함.]"),
        "subs": [
            ["(a)", "Sketch the signal x(t)."],
            ["(b)", "Evaluate the DT sequence x[n] = x(t)|<sub>t=n/4</sub>.  "
                    "[Show the table for n = -3, -2, ..., 6, 7.]"],
            ["(c)", "Evaluate the energy of x(t).  [과정 3단계 이상 기재, 각 구간별 적분식 기재]"],
        ],
    },
    15: {
        "title": "임펄스 함수의 적분 평가",
        "intro": "Answer the following questions for impulse function.",
        "subs": [
            ["(a)", "∫<sub>-1</sub><sup>1</sup> (1 + sin t) δ(t + π/2) dt"],
            ["(b)", "∫<sub>-π</sub><sup>π</sup> e<sup>-0.5t</sup> (t + 2)<sup>2</sup> δ(t + 2) dt"],
            ["(c)", "∫<sub>0</sub><sup>5</sup> t<sup>2</sup> cos πt · u(t - 3) δ(t - 2) dt"],
            ["(d)", "∫<sub>0</sub><sup>5</sup> t<sup>2</sup> cos πt · u(3 - t) δ(t - 2) dt"],
            ["(e)", "∫<sub>0</sub><sup>5</sup> t<sup>2</sup> cos πt · u(3 - t) δ(2t - 2) dt"],
            ["(f)", "Show that x(t) * δ(t - t<sub>0</sub>) = x(t - t<sub>0</sub>) for continuous x(t)."],
        ],
    },
    16: {
        "title": "선형성·시불변성 판별 (증명)",
        "intro": ("Determine if the following systems are linear and/or time-invariant. Give "
                  "appropriate proofs.  [Note: y(t) = f{x(t)}, y[n] = f{x[n]}, f{·}: system function]  "
                  "[주의: 적절한 증명이 없는 경우, 정답으로 인정하지 아니함.]"),
        "subs": [
            ["(a)", "dy(t)/dt + 2y(t) = x(t)"],
            ["(b)", "dy(t)/dt + t y(t) = 2x(t)"],
            ["(c)", "dy(t)/dt + y<sup>2</sup>(t) = 2x(t)"],
            ["(d)", "y(t) = cos[x(t)]"],
            ["(e)", "dy(t)/dt + cos(t) y(t) = 2x(t)"],
            ["(f)", "d<sup>2</sup>y(t)/dt<sup>2</sup> + 3 dy(t)/dt + 2y(t) = x(t)"],
            ["(g)", "d<sup>2</sup>y(t)/dt<sup>2</sup> + 2y(t) dy(t)/dt = x(t)"],
        ],
    },
    17: {
        "title": "CT 신호의 다양한 표현 예시",
        "intro": "Provide some examples of continuous-time (CT) signals in different representation forms.",
        "subs": [
            ["(a)", "Mathematical Function"],
            ["(b)", "Graphical Representation"],
            ["(c)", "Tabular Representation"],
        ],
    },
    18: {
        "title": "DT 신호의 다양한 표현 예시",
        "intro": "Provide some examples of discrete-time (DT) signals in different representation forms.",
        "subs": [
            ["(a)", "Mathematical Function"],
            ["(b)", "Graphical Representation"],
            ["(c)", "Tabular Representation"],
        ],
    },
    19: {
        "title": "정현파의 진폭·주파수·위상·피크 이동",
        "intro": "Answer the following questions.",
        "subs": [
            ["(a)", "Consider a sinusoidal signal defined by x(t) = 5 cos(10πt + π/4). Determine the "
                    "amplitude, the frequency, and the phase, respectively. Also, find how far the peak "
                    "of the sinusoidal signal is shifted toward right or left (from the time reference "
                    "point t = 0)."],
            ["(b)", "Consider a sinusoidal signal defined by x(t) = 8 sin(20t + π/4). Determine the "
                    "amplitude, frequency, and phase, respectively. Also, find how far the peak of the "
                    "sinusoidal signal is shifted toward right or left (from the time reference point "
                    "t = 0)."],
            ["(c)", "Given the frequency of 5 Hz, the amplitude of 4 volt, and the phase of π/2, find "
                    "the mathematical expression of the corresponding sinusoidal signal x(t)."],
        ],
    },
}
