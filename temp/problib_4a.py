# -*- coding: utf-8 -*-
"""종합과제 4 문제 라이브러리 (RLC 회로 문제 [20]-[22] 제외)."""

PROBLEMS = {
    3: {
        "title": "신호의 크기/위상 스펙트럼",
        "intro": "",
        "subs": [
            ["", "Find the magnitude and phase spectra of a signal x(t) = e<sup>-4t</sup> cos(2t) u(t)."],
        ],
    },
    4: {
        "title": "시간영역 컨볼루션 (출력 신호)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t</sup>u(t) and the input signal x(t) = e<sup>-3t</sup>u(t). Find the output signal y(t) of the LTI system to the input signal x(t), using the time-domain convolution. <b>[과정 제시]</b>"],
        ],
    },
    5: {
        "title": "주파수영역 접근 (FT 컨볼루션 성질)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t</sup>u(t) ↔ H(ω) = 1/(1+jω) and the input signal x(t) = e<sup>-3t</sup>u(t) ↔ X(ω) = 1/(3+jω). Find the output signal y(t) of the LTI system to the input signal x(t), using the frequency-domain approach (i.e., the FT convolution property). <b>[과정 제시]</b>"],
        ],
    },
    6: {
        "title": "출력 스펙트럼 Y(ω)의 크기/위상 스펙트럼",
        "intro": "",
        "subs": [
            ["", "Use intermediate results in Problem [5] to find the output spectrum Y(ω) of the LTI system to the input spectrum X(ω). Then, find the magnitude and phase spectra for Y(ω), respectively."],
        ],
    },
    7: {
        "title": "시간영역 컨볼루션 (동일 임펄스응답·입력)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t/2</sup>u(t) and the input signal x(t) = e<sup>-t/2</sup>u(t). Find the output signal y(t) of the LTI system to the input signal x(t), using the time-domain convolution."],
        ],
    },
    8: {
        "title": "주파수영역 접근 (FT 컨볼루션 성질)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t/2</sup>u(t) ↔ H(ω) = 2/(1+j2ω) and the input signal x(t) = e<sup>-t/2</sup>u(t) ↔ X(ω) = 2/(1+j2ω). Find the output signal y(t) of the LTI system to the input signal x(t), using the frequency-domain approach (i.e., the FT convolution property)."],
        ],
    },
    9: {
        "title": "출력 스펙트럼 Y(ω)의 크기/위상 스펙트럼",
        "intro": "",
        "subs": [
            ["", "Use intermediate results in Problem [8] to find the output spectrum Y(ω) of the LTI system to the input spectrum X(ω). Then, find the magnitude and phase spectra of Y(ω), respectively."],
        ],
    },
    10: {
        "title": "FT 컨볼루션 성질 (주기·비주기 혼합 입력)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t/2</sup>u(t) and the input signal x(t) = 4 + 8 cos(t + π/4) + 10 cos(3t - π/4) + e<sup>-t/2</sup>u(t). Find the output signal y(t) of the LTI system to the input signal x(t). <b>[Use the FT convolution property.]</b>"],
        ],
    },
    11: {
        "title": "3차 미분방정식 LTI 시스템의 주파수응답",
        "intro": "",
        "subs": [
            ["", "Consider the following LTI system as d<sup>3</sup>y(t)/dt<sup>3</sup> + 6 d<sup>2</sup>y(t)/dt<sup>2</sup> + 11 dy(t)/dt + 6 y(t) = 2 dx(t)/dt + 8 x(t). Find the frequency response H(ω) of the LTI system, and then find the magnitude and phase responses, respectively. (Hint: The output-side polynomial includes a factor of (1 + jω).)"],
        ],
    },
    12: {
        "title": "3차 미분방정식 LTI 시스템의 주파수응답",
        "intro": "",
        "subs": [
            ["", "Consider the following LTI system as d<sup>3</sup>y(t)/dt<sup>3</sup> + 6 d<sup>2</sup>y(t)/dt<sup>2</sup> + 11 dy(t)/dt + 6 y(t) = 2 dx(t)/dt + 4 x(t). Find the frequency response H(ω) of the LTI system, and then find the magnitude and phase responses, respectively. (Hint: The output-side polynomial includes a factor of (1 + jω).)"],
        ],
    },
    13: {
        "title": "2차 미분방정식 LTI 시스템의 주파수응답",
        "intro": "",
        "subs": [
            ["", "Consider the following LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> + 3 dy(t)/dt + 2 y(t) = dx(t)/dt + 3 x(t). Find the frequency response H(ω) of the LTI system, and then find the magnitude and phase responses, respectively."],
        ],
    },
    14: {
        "title": "출력 스펙트럼 Y(ω) (입력 e<sup>-3t</sup>u(t))",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output spectrum Y(ω) of the LTI system to the input signal x(t) = e<sup>-3t</sup>u(t), and then find the magnitude and phase spectra, respectively."],
        ],
    },
    15: {
        "title": "출력 신호 y(t) (입력 e<sup>-3t</sup>u(t))",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output signal y(t) of the LTI system to the input signal x(t) = e<sup>-3t</sup>u(t). <b>[Use the FT convolution property.]</b>"],
        ],
    },
    16: {
        "title": "출력 스펙트럼 Y(ω) (입력 e<sup>-t</sup>u(t))",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output spectrum Y(ω) of the LTI system to the input signal x(t) = e<sup>-t</sup>u(t), and then find the magnitude and phase spectra, respectively."],
        ],
    },
    17: {
        "title": "출력 신호 y(t) (입력 e<sup>-t</sup>u(t))",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output signal y(t) of the LTI system to the input signal x(t) = e<sup>-t</sup>u(t). <b>[Use the FT convolution property.]</b>"],
        ],
    },
    18: {
        "title": "출력 스펙트럼 Y(ω) (주기 입력)",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output spectrum Y(ω) of the LTI system to the input signal x(t) = 1 + 2 cos t + 4 cos 3t, and then find the magnitude and phase spectra, respectively. <b>[Use the FT convolution property.]</b>"],
        ],
    },
    19: {
        "title": "출력 신호 y(t) (주기 입력)",
        "intro": "",
        "subs": [
            ["", "Consider the LTI system given in Problem [13]. Find the output signal y(t) of the LTI system to the input signal x(t) = 1 + 2 cos t + 4 cos 3t. <b>[Use the FT convolution property.]</b>"],
        ],
    },
    23: {
        "title": "주기 입력에 대한 출력의 푸리에 급수 표현",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the frequency response H(ω) = ω<sub>0</sub>/(ω<sub>0</sub>+jω). Find the Fourier series representation of the output signal y(t), in response to the periodic input signal x(t) = Σ<sub>k=-∞</sub><sup>∞</sup> c<sub>k</sub><sup>x</sup> e<sup>jkω<sub>0</sub>t</sup> (c<sub>k</sub><sup>x</sup> = 1/(1 - jk))."],
        ],
    },
    24: {
        "title": "주기 입력에 대한 출력의 푸리에 급수 표현",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the frequency response H(ω) = e<sup>-jω/10</sup> for |ω| ≤ 12π, and 0 otherwise. Find the Fourier series representation of the output signal y(t), in response to the periodic input signal x(t) = Σ<sub>k=-∞</sub><sup>∞</sup> c<sub>k</sub><sup>x</sup> e<sup>j2πkt</sup> (c<sub>k</sub><sup>x</sup> = 1/(1 + |k|))."],
        ],
    },
}
