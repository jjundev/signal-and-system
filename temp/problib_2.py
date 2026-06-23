# -*- coding: utf-8 -*-
# 종합과제2 (Homework 2) — Problems [1]–[23]
# Schema: PROBLEMS[n] = {"title", "intro", "subs": [[label, text], ...]}
# 마크업: <sub>/<sup> 첨자, ASCII '/' 분수, ASCII '*' 합성곱. 리터럴 '<'는 &lt;.

PROBLEMS = {
    1: {
        "title": "DT LTI 입출력 관계 (차분식·합성곱합)",
        "intro": ("Describe the input-output relationship of a discrete-time (DT) linear "
                  "time-invariant (LTI) system. Assume the input x[n] and the output y[n], "
                  "the impulse response h[n]."),
        "subs": [
            ["(a)", "In the form of difference equation."],
            ["(b)", "In the form of convolution sum."],
        ],
    },
    2: {
        "title": "DT LTI zero-state 조건",
        "intro": "",
        "subs": [
            ["", "State the conditions for “zero-state” in the following DT LTI system as: "
                 "y[n] + y[n-2] - y[n-3] = 2x[n] - 2x[n-1]"],
        ],
    },
    3: {
        "title": "CT LTI 입출력 관계 (미분식·합성곱적분)",
        "intro": ("Describe the input-output relationship of a continuous-time (CT) linear "
                  "time-invariant (LTI) system. Assume the input x(t) and the output y(t), "
                  "the impulse response h(t)."),
        "subs": [
            ["(a)", "In the form of differential equation."],
            ["(b)", "In the form of convolution integral."],
        ],
    },
    4: {
        "title": "CT LTI zero-state 조건 (3차 ODE)",
        "intro": "",
        "subs": [
            ["", "State the conditions for “zero-state” in the following CT LTI system as: "
                 "d<sup>3</sup>y/dt<sup>3</sup> + a<sub>1</sub> dy/dt + a<sub>0</sub> y = "
                 "b<sub>2</sub> d<sup>2</sup>x/dt<sup>2</sup> + b<sub>1</sub> dx/dt + b<sub>0</sub> x"],
        ],
    },
    5: {
        "title": "단위계단 함수의 합으로 분해",
        "intro": "",
        "subs": [
            ["", "Decompose the signal x(t) shown in the figure into a sum of unit step functions."],
        ],
    },
    6: {
        "title": "계단응답을 이용한 출력 y(t) 도출·작도",
        "intro": ("Given the response of a CT LTI system to the unit step function u(t), "
                  "y<sub>u</sub>(t) = u(t) * h(t) (as shown below), find and plot the output of the "
                  "CT LTI system y(t), to the signal x(t) given in Problem [5]. Here, h(t) stands for "
                  "the impulse response of the CT LTI system under consideration."),
        "subs": [
            ["", "Find and plot y(t)."],
        ],
    },
    7: {
        "title": "시스템 임펄스응답 도출",
        "intro": "",
        "subs": [
            ["", "Find the impulse response of the CT LTI system given in Problem [6].  "
                 "[Hint: Use the derivative property of the convolution.]"],
        ],
    },
    8: {
        "title": "h(t)=e<sup>-t</sup>u(t) 계단·합성 입력 응답",
        "intro": ("For an LTI system with the impulse response of h(t) = e<sup>-t</sup>u(t), answer "
                  "the following questions.  (u(t) stands for the unit step function.)"),
        "subs": [
            ["(a)", "Find the system response y<sub>u</sub>(t) to the unit step function u(t)."],
            ["(b)", "Find the system responses y<sub>2</sub>(t) and y<sub>6</sub>(t) to u(t-2) and "
                    "u(t-6), respectively."],
            ["(c)", "Find the system response y(t) to x(t) = 2u(t) - 3u(t-2) + u(t-6)."],
            ["(d)", "Using the result from (c), evaluate the following values as y(0), y(2), y(4), "
                    "y(6), y(8), y(∞)."],
        ],
    },
    9: {
        "title": "DT 신호를 단위임펄스 수열의 합으로 분해",
        "intro": "",
        "subs": [
            ["", "Decompose the DT signal x[n] shown in the figure into a sum of unit impulse sequences."],
        ],
    },
    10: {
        "title": "DT LTI 재귀식·임펄스응답·계단응답",
        "intro": ("Given the following DT LTI system as "
                  "y[n+2] - 0.5y[n+1] + 0.5y[n] = x[n+2] - x[n], answer the following questions.  "
                  "[Hint: Use the recursion process.]"),
        "subs": [
            ["(a)", "Describe the DT LTI system in a recursive form for y[n] after reindexing."],
            ["(b)", "Obtain a part of the system’s impulse response by using the recursive process."],
            ["(c)", "Obtain a part of the output sequence to the unit step sequence (No ICs)."],
        ],
    },
    11: {
        "title": "DT 임펄스응답 h[n]의 출력 (중첩·합성곱)",
        "intro": "Given the impulse response of a DT LTI system, h[n] shown in the figure, answer "
                 "the questions.",
        "subs": [
            ["(a)", "Obtain the output y<sub>1</sub>[n] to the input x<sub>1</sub>[n] = 2δ[n]."],
            ["(b)", "Obtain the output y<sub>2</sub>[n] to the input x<sub>2</sub>[n] = δ[n-1]."],
            ["(c)", "Obtain the output y<sub>3</sub>[n] to the input "
                    "x<sub>3</sub>[n] = 0.5x<sub>1</sub>[n] - x<sub>2</sub>[n], by using the "
                    "superposition principle."],
            ["(d)", "Obtain the output y<sub>3</sub>[n] to the input "
                    "x<sub>3</sub>[n] = 0.5x<sub>1</sub>[n] - x<sub>2</sub>[n], by computing the "
                    "convolution sum analytically."],
        ],
    },
    12: {
        "title": "DT 합성곱합 (해석적): a<sup>n</sup>u[n] * [1-b<sup>n</sup>]u[n]",
        "intro": "",
        "subs": [
            ["", "Given two DT sequences such as x[n] = a<sup>n</sup>u[n] and "
                 "h[n] = [1 - b<sup>n</sup>]u[n], compute the convolution sum analytically."],
        ],
    },
    13: {
        "title": "DT 합성곱합 (도식적)",
        "intro": "",
        "subs": [
            ["", "Given two DT sequences h[n] and x[n] shown in the figures, compute the "
                 "convolution sum graphically."],
        ],
    },
    14: {
        "title": "CT 임펄스응답 h(t)의 출력 (중첩·합성곱)",
        "intro": "Given the impulse response of a CT LTI system, h(t) shown in the figure, answer "
                 "the questions.",
        "subs": [
            ["(a)", "Obtain the output y<sub>1</sub>(t) to the input x<sub>1</sub>(t) = 2δ(t)."],
            ["(b)", "Obtain the output y<sub>2</sub>(t) to the input x<sub>2</sub>(t) = δ(t-2)."],
            ["(c)", "Obtain the output y<sub>3</sub>(t) to the input "
                    "x<sub>3</sub>(t) = x<sub>1</sub>(t) - 2x<sub>2</sub>(t), by using the "
                    "superposition principle."],
            ["(d)", "Obtain the output y<sub>3</sub>(t) to the input "
                    "x<sub>3</sub>(t) = x<sub>1</sub>(t) - 2x<sub>2</sub>(t), by computing the "
                    "convolution integral analytically."],
        ],
    },
    15: {
        "title": "CT 합성곱적분 (해석적): e<sup>-at</sup>u(t) * e<sup>-bt</sup>u(t)",
        "intro": "",
        "subs": [
            ["", "Given two CT signals such as x(t) = e<sup>-at</sup>u(t) and h(t) = e<sup>-bt</sup>u(t), "
                 "compute the convolution integral analytically."],
        ],
    },
    16: {
        "title": "CT 합성곱적분 (도식적)",
        "intro": "",
        "subs": [
            ["", "Given two CT signals h(t) and x(t) shown in the figures, compute the convolution "
                 "integral graphically."],
        ],
    },
    17: {
        "title": "CT 합성곱적분: ∏((t-1)/2) * e<sup>-t</sup>u(t)",
        "intro": "",
        "subs": [
            ["", "Given two CT signals such as h(t) = ∏((t-1)/2) and x(t) = e<sup>-t</sup>u(t), "
                 "compute the convolution integral."],
        ],
    },
    18: {
        "title": "정현파 진폭·위상·주파수 변화 작도",
        "intro": "Given a sinusoidal signal x(t) = 1 cos(2πt), answer the following questions as:",
        "subs": [
            ["(a)", "Plot x(t), x<sub>1</sub>(t) = 2 cos(2πt), and x<sub>2</sub>(t) = (1/2) cos(2πt) "
                    "on the same graph."],
            ["(b)", "Plot x(t), x<sub>1</sub>(t) = 1 cos(2πt - π/2), and "
                    "x<sub>2</sub>(t) = 1 cos(2πt + π/2) on the same graph."],
            ["(c)", "Plot x(t), x<sub>1</sub>(t) = 1 cos(4πt), and x<sub>2</sub>(t) = 1 cos(πt) "
                    "on the same graph."],
        ],
    },
    19: {
        "title": "회전속도 다른 두 정현파의 합 작도",
        "intro": "",
        "subs": [
            ["", "Plot a signal consisting of two sinusoids with two different angular rotating speeds "
                 "such as ω<sub>1</sub> = 4π/s and ω<sub>2</sub> = 8π/s. Here, assume the same "
                 "amplitude and the phase difference by π."],
        ],
    },
    20: {
        "title": "w(t)의 cos형·선스펙트럼·복소지수 표현",
        "intro": ("Given a signal w(t) = -4 - 10 cos(20πt + 60°) - 4 sin(80πt), answer the following "
                  "questions."),
        "subs": [
            ["(a)", "Convert w(t) to “cos”-form."],
            ["(b)", "Plot the one-sided line spectrum of w(t)."],
            ["(c)", "Represent w(t) in complex exponential form."],
            ["(d)", "Plot the two-sided line spectrum of w(t)."],
        ],
    },
    21: {
        "title": "주파수응답 H(ω)=[1-|ω|/20]e<sup>-j(π/40)ω</sup> 입출력",
        "intro": ("Given an LTI system with the frequency response "
                  "H(ω) = [1 - |ω|/20] e<sup>-j(π/40)ω</sup>, answer the following questions."),
        "subs": [
            ["(a)", "Plot the two-sided line spectrum of the input signal, "
                    "x(t) = 4 + 8 cos(10t + 90°) + 4 sin(20t) + 8 cos(40t - 90°), with respect to ω."],
            ["(b)", "Plot the two-sided line spectrum of the output signal, y(t)."],
            ["(c)", "Obtain the output signal y(t) in (b) as a sum of (cosine) sinusoids."],
        ],
    },
    22: {
        "title": "주파수응답 H(ω)=-cos(ω/20)e<sup>-j(ω/40)</sup> 출력",
        "intro": ("Given an LTI system with the frequency response "
                  "H(ω) = -cos(ω/20) e<sup>-j(ω/40)</sup>, obtain the output signal y(t) of the LTI "
                  "system to the following input signal x(t) as "
                  "x(t) = 4 + 4 cos(20πt) + 8 sin(40πt)."),
        "subs": [
            ["", "Obtain the output signal y(t)."],
        ],
    },
    23: {
        "title": "주파수응답 H(ω)=cos(πω/40) 입출력",
        "intro": ("Given an LTI system with the frequency response H(ω) = cos(πω/40), answer the "
                  "following questions."),
        "subs": [
            ["(a)", "Plot the two-sided line spectrum of the input signal, "
                    "x(t) = 4 + 8 cos(10πt + 90°) + 4 sin(20t) + 8 cos(40t - 90°), with respect to ω."],
            ["(b)", "Plot the two-sided line spectrum of the output signal, y(t)."],
            ["(c)", "Obtain the output signal y(t) in (b) as a sum of (cosine) sinusoids."],
        ],
    },
}
