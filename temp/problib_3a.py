# -*- coding: utf-8 -*-
# 종합과제3 — Problems [1]–[17]
# Schema: PROBLEMS[n] = {"title", "intro", "subs": [[label, text], ...]}

PROBLEMS = {
    1: {
        "title": "양극성 펄스열 복소지수 FS 표현",
        "intro": "Show that a periodic signal x(t) can be represented by its complex exponential FS as follow:",
        "subs": [
            ["", "For the bipolar pulse train x(t) shown in the figure (amplitude ±V, pulse width τ, period T), show that x(t) = Σ<sub>k=−∞</sub><sup>∞</sup> c<sub>k</sub><sup>x</sup> e<sup>j2πk(1/T)t</sup>, with c<sub>k</sub><sup>x</sup> = V[2τ−T]/T for k = 0, and c<sub>k</sub><sup>x</sup> = 2V(τ/T) sinc(kτ/T) for k ≠ 0."],
        ],
    },
    2: {
        "title": "±V 구형파 복소지수 FS 표현",
        "intro": "Show that a periodic signal y(t) can be represented by its complex exponential FS as:",
        "subs": [
            ["", "For the ±V square wave y(t) shown in the figure (amplitude V, period T), show that y(t) = Σ<sub>k=−∞</sub><sup>∞</sup> c<sub>k</sub><sup>y</sup> e<sup>j2πk(1/T)t</sup>, with c<sub>k</sub><sup>y</sup> = 2V/(jπk) for odd k, and c<sub>k</sub><sup>y</sup> = 0 for even k."],
        ],
    },
    3: {
        "title": "z(t)=x(t)|<sub>τ=T/2</sub> FS 표현",
        "intro": "",
        "subs": [
            ["", "Setting z(t) = x(t)|<sub>τ=T/2</sub> from Problem [1], find the Fourier series representation of z(t)."],
        ],
    },
    4: {
        "title": "시간이동으로 y(t) 계수 유도",
        "intro": "",
        "subs": [
            ["", "Noting y(t) = x(t − T/4)|<sub>τ=T/2</sub> from Problems [1] and [2], show that the Fourier coefficients {c<sub>k</sub><sup>y</sup>} for y(t) in Problem [2] can be obtained by computing the Fourier coefficients for x(t − T/4)|<sub>τ=T/2</sub>."],
        ],
    },
    5: {
        "title": "코사인 합 신호의 복소지수 FS 계수",
        "intro": "Find complex exponential Fourier coefficients of the following signals as:",
        "subs": [
            ["(a)", "z<sub>1</sub>(t) = 7 + 4 cos(2t + π/4) + 5 cos(2.5t − π/4) − 6 cos(3t + π/2)"],
            ["(b)", "z<sub>2</sub>(t) = −5 + 2 cos(2πt + π/4) + 6 cos(6πt − π/4) − 8 cos(8πt + π/2)"],
            ["(c)", "z<sub>3</sub>(t) = 4 cos(πt − π/4) − 7 cos(7πt + π/2)"],
            ["(d)", "z<sub>4</sub>(t) = −5 + 4 cos(4πt − π/4) − 8 cos(8πt + π/2)"],
            ["(e)", "z<sub>5</sub>(t) = −5 + 4 cos(πt − π/4) − 8 cos(3t + π/2)"],
        ],
    },
    6: {
        "title": "x(t)|<sub>τ=T/2</sub> 양면 선스펙트럼",
        "intro": "",
        "subs": [
            ["", "Plot the two-sided line spectrum of the periodic signal x(t)|<sub>τ=T/2</sub> given in Problem [1]."],
        ],
    },
    7: {
        "title": "y(t) 양면 선스펙트럼",
        "intro": "",
        "subs": [
            ["", "Plot the two-sided line spectrum of the periodic signal y(t) given in Problem [2]."],
        ],
    },
    8: {
        "title": "z<sub>1</sub>, z<sub>2</sub>, z<sub>5</sub> 양면 선스펙트럼",
        "intro": "",
        "subs": [
            ["", "Plot the two-sided line spectrum of the signals z<sub>1</sub>(t), z<sub>2</sub>(t), and z<sub>5</sub>(t) given in Problem [5]."],
        ],
    },
    9: {
        "title": "x(t)|<sub>τ=T/2</sub> 평균전력 (시간영역)",
        "intro": "",
        "subs": [
            ["", "Evaluate the average power of the periodic signal x(t)|<sub>τ=T/2</sub> given in Problem [1], in a time-domain."],
        ],
    },
    10: {
        "title": "y(t) 평균전력 (시간영역)",
        "intro": "",
        "subs": [
            ["", "Evaluate the average power of the periodic signal y(t) given in Problem [2], in a time-domain."],
        ],
    },
    11: {
        "title": "z<sub>1</sub>, z<sub>2</sub> 평균전력 (시간영역)",
        "intro": "",
        "subs": [
            ["", "Evaluate the average power of the periodic signals z<sub>1</sub>(t) and z<sub>2</sub>(t) given in Problem [5], in a time-domain."],
        ],
    },
    12: {
        "title": "x(t)|<sub>τ=T/2</sub> 평균전력 (주파수영역)",
        "intro": "",
        "subs": [
            ["", "Evaluate the average power of the periodic signal x(t)|<sub>τ=T/2</sub> given in Problem [1], in a frequency-domain."],
        ],
    },
    13: {
        "title": "y(t) 부분합 평균전력",
        "intro": "Consider the periodic signal y(t) given in Problem [2]. Evaluate the respective average powers for the following cases as:",
        "subs": [
            ["(a)", "The dc and fundamental components"],
            ["(b)", "The dc through the 2<sup>nd</sup> harmonic components"],
            ["(c)", "The dc through the 3<sup>rd</sup> harmonic components"],
        ],
    },
    14: {
        "title": "z<sub>1</sub>, z<sub>2</sub> 평균전력 (주파수영역)",
        "intro": "",
        "subs": [
            ["", "Evaluate the respective average powers of the periodic signals z<sub>1</sub>(t) and z<sub>2</sub>(t) given in Problem [5], in a frequency-domain."],
        ],
    },
    15: {
        "title": "LTI 시스템 출력 y<sup>s</sup>(t) (코사인 합)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the frequency response H(ω) = [1 − |ω|/2] e<sup>−j(π/4)ω</sup>. Find the system output y<sup>s</sup>(t) (in a sum of cosines) to dc through 5<sup>th</sup>-harmonic components of the periodic input y(t) given in Problem [2]. Assume T = 2π s (i.e., ω<sub>0</sub> = 1 rad/s)."],
        ],
    },
    16: {
        "title": "LTI 시스템 출력 y<sub>z</sub><sup>s</sup>(t)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the frequency response H(ω) = [1 − |ω|/2] e<sup>−j(π/4)ω</sup>. Find the system output y<sub>z</sub><sup>s</sup>(t) to the periodic input z<sub>1</sub>(t) given in Problem [5]."],
        ],
    },
    17: {
        "title": "y<sub>z</sub><sup>s</sup>(t) 평균전력",
        "intro": "",
        "subs": [
            ["", "Evaluate the average power of the system output y<sub>z</sub><sup>s</sup>(t) in Problem [16]."],
        ],
    },
}
