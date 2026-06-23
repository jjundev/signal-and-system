# -*- coding: utf-8 -*-
"""종합과제3 problem library (problems [20], [22]-[40], excluding [21])."""

PROBLEMS = {
    20: {
        "title": "크기/위상 스펙트럼",
        "intro": "",
        "subs": [
            ["", "Let X(ω) = (c − jω)/((a + jω)(b + jω)) (a, b, c &gt; 0). "
                 "Find the expression for magnitude spectrum |X(ω)| and the expression "
                 "for phase spectrum ∠X(ω)."],
        ],
    },
    22: {
        "title": "스펙트럼 스케일링 x(2t)",
        "intro": "Consider a signal x(t) defined by the spectrum X(f) shown in the figure below "
                 "(a rectangle of height 2 over −10 ≤ f ≤ 10).",
        "subs": [
            ["", "Find and plot the spectrum of x(2t), and determine the bandwidth of x(2t)."],
        ],
    },
    23: {
        "title": "스펙트럼 스케일링 x(t/2)",
        "intro": "Consider a signal x(t) defined by the spectrum X(f) shown in the figure below "
                 "(a rectangle of height 2 over −10 ≤ f ≤ 10).",
        "subs": [
            ["", "Find and plot the spectrum of x(t/2), and determine the bandwidth of x(t/2)."],
        ],
    },
    24: {
        "title": "스펙트럼 스케일링 y(2t)",
        "intro": "Consider a signal y(t) defined by the spectrum Y(f) shown in the figure below "
                 "(a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30).",
        "subs": [
            ["", "Find and plot the spectrum of y(2t), and determine the bandwidth of y(2t)."],
        ],
    },
    25: {
        "title": "스펙트럼 스케일링 y(t/2)",
        "intro": "Consider a signal y(t) defined by the spectrum Y(f) shown in the figure below "
                 "(a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30).",
        "subs": [
            ["", "Find and plot the spectrum of y(t/2), and determine the bandwidth of y(t/2)."],
        ],
    },
    26: {
        "title": "스펙트럼 합성 x(3t)+y(2t)",
        "intro": "Consider signals x(t) and y(t) defined by the spectra X(f) and Y(f), respectively, "
                 "shown in the figures below. X(f) is a rectangle of height 3 over −10 ≤ f ≤ 10, and "
                 "Y(f) is a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30.",
        "subs": [
            ["", "Find and plot the spectrum of x(3t) + y(2t), and determine the bandwidth of "
                 "x(3t) + y(2t)."],
        ],
    },
    27: {
        "title": "시간이동 크기/위상 스펙트럼",
        "intro": "Consider a signal y(t) defined by the spectrum Y(f) shown in the figure below "
                 "(a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30).",
        "subs": [
            ["", "Find and plot the magnitude and phase spectra of y<sub>s</sub>(t) = y(t − 1/60), "
                 "respectively."],
        ],
    },
    28: {
        "title": "변조 x(t)·2cos",
        "intro": "Consider a signal x(t) defined by the spectrum X(f) shown in the figure below "
                 "(a rectangle of height 2 over −10 ≤ f ≤ 10).",
        "subs": [
            ["(a)", "Plot the spectrum of x(t) · 2cos 10πt."],
            ["(b)", "Plot the spectrum of x(t) · 2 cos 20πt."],
            ["(c)", "Plot the spectrum of x(t) · 2 cos 30πt."],
        ],
    },
    29: {
        "title": "LTI 시스템 설계",
        "intro": "Consider an LTI system with the following input signal x(t) as<br/>"
                 "x(t) = −10 + 10cos(5πt + π/4) + 10cos(20πt) + 10cos(30πt) + 10cos(35πt).<br/>"
                 "(Hint: Use the convolution property and time-shift property.)",
        "subs": [
            ["(a)", "Design an LTI system (i.e., frequency response H(f)) that can produce the "
                    "following output signal as<br/>"
                    "y(t) = −10 + 10cos(5πt + π/8) + 10cos(20πt − π/2)"],
            ["(b)", "Design an LTI system (i.e., frequency response H(f)) that can produce the "
                    "following output signal as<br/>"
                    "y(t) = 10cos(5πt) + 10cos(20πt − π) + 10cos(30πt − 3π/2)"],
        ],
    },
    30: {
        "title": "시간이동 지수신호의 FT",
        "intro": "",
        "subs": [
            ["", "Find the FT expression of y(t) = e<sup>−at</sup>u(t − t<sub>0</sub>), and the "
                 "expressions for magnitude and phase spectra, respectively. "
                 "(Hint: Use the time shift property.)"],
        ],
    },
    31: {
        "title": "감쇠 지수신호의 FT",
        "intro": "",
        "subs": [
            ["", "Find the Fourier transform of x(t), where x(t) is the decaying exponential "
                 "e<sup>−2t</sup> for t ≥ 0 (starting at value 1 at t = 0 and reaching e<sup>−2</sup> "
                 "at t = 1) and 0 for t &lt; 0, as shown in the figure."],
        ],
    },
    32: {
        "title": "스케일링 후 컨볼루션 x(2t)∗y(t)",
        "intro": "Consider signals x(t) and y(t) defined by the spectra X(f) and Y(f), respectively, "
                 "shown in the figures below. X(f) is a rectangle of height 2 over −10 ≤ f ≤ 10, and "
                 "Y(f) is a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30.",
        "subs": [
            ["", "Find and plot the spectrum of x(2t) ∗ y(t), and determine the bandwidth of "
                 "x(2t) ∗ y(t)."],
        ],
    },
    33: {
        "title": "곱 신호의 스펙트럼 x(t)y(t)",
        "intro": "Consider signals x(t) and y(t) defined by the spectra X(f) and Y(f), respectively, "
                 "shown in the figures below. X(f) is a rectangle of height 2 over −10 ≤ f ≤ 10, and "
                 "Y(f) is a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30.",
        "subs": [
            ["", "Find and plot the spectrum of x(t)y(t), and determine the bandwidth of x(t)y(t)."],
        ],
    },
    34: {
        "title": "AM 변조/복조",
        "intro": "Answer the following questions for a message signal x(t) with the spectrum X(f) "
                 "shown in the figure below (a triangular/trapezoidal baseband spectrum of peak height 1 "
                 "spanning −B<sub>2</sub> ≤ f ≤ B<sub>2</sub>, flat at height 1 over B<sub>1</sub> ≤ f ≤ B<sub>2</sub>).",
        "subs": [
            ["(a)", "Find the spectrum expression C(f) of c(t) = 2cos(2πf<sub>0</sub>t) and plot it."],
            ["(b)", "Find the Fourier transform expression X<sub>c</sub>(f) for "
                    "x<sub>c</sub>(t) = [1 + x(t)] · 2cos(2πf<sub>0</sub>t) in terms of X(f) and plot it."],
            ["(c)", "Find the Fourier transform expression Z(f) for "
                    "z(t) = x<sub>c</sub>(t) · cos(2πf<sub>0</sub>t) in terms of X(f) and plot it."],
            ["(d)", "Apply a lowpass filtering to z(t) with the frequency response "
                    "H<sub>LP</sub>(f) = 1 for |f| ≤ f<sub>0</sub>, 0 for |f| &gt; f<sub>0</sub>, "
                    "in order to obtain the baseband signal and plot the spectrum of the recovered "
                    "baseband signal."],
            ["(e)", "Apply a highpass filtering to the recovered baseband signal with the frequency "
                    "response H<sub>HP</sub>(f) = 0 for |f| &lt; B<sub>1</sub>, 1 for |f| ≥ B<sub>1</sub>, "
                    "in order to obtain the message signal, and plot the spectrum of the recovered "
                    "message signal."],
        ],
    },
    35: {
        "title": "차분 시스템 y(t)=x(t)−x(t−1/10)",
        "intro": "Consider an LTI system with a system input signal x(t) defined by the spectrum X(f) "
                 "shown in the figure below (a rectangle of height 2 over −10 ≤ f ≤ 10) and the system "
                 "output signal given by y(t) = x(t) − x(t − 1/10). Answer the following questions.",
        "subs": [
            ["(a)", "Find the frequency response of the LTI system, H(f)."],
            ["(b)", "Find the magnitude response of the LTI system, |H(f)|."],
            ["(c)", "Find the phase response of the LTI system, ∠H(f)."],
            ["(d)", "Find the output spectrum Y(f)."],
            ["(e)", "Find the magnitude spectrum |Y(f)|."],
            ["(f)", "Find the phase spectrum ∠Y(f)."],
        ],
    },
    36: {
        "title": "임펄스응답 h(t)=e^(−t)u(t)",
        "intro": "Answer the following questions for an LTI system with the impulse response "
                 "h(t) = e<sup>−t</sup>u(t).",
        "subs": [
            ["(a)", "The frequency response H(ω)."],
            ["(b)", "Find the output signal y(t) of LTI system, when the input signal "
                    "x(t) = 10 + 10 cos t + 10 cos 2t is given. (Hint: Use the convolution property.)"],
        ],
    },
    37: {
        "title": "신호 에너지 계산",
        "intro": "Consider signals x(t) and y(t) with the spectra X(f) and Y(f), respectively, "
                 "shown in the figures below. X(f) is a rectangle of height 2 over −10 ≤ f ≤ 10, and "
                 "Y(f) is a bandpass spectrum of height 1 over 10 ≤ |f| ≤ 30.",
        "subs": [
            ["", "Evaluate energies of the signals x(t) and y(t), respectively."],
        ],
    },
    38: {
        "title": "주기신호 크기 스펙트럼",
        "intro": "",
        "subs": [
            ["", "Plot the magnitude spectrum of the periodic signal y(t) given in Problem [2]."],
        ],
    },
    39: {
        "title": "시간이동 차이신호 스펙트럼",
        "intro": "Given X(f) = ℱ{x(t)} and Y(f) = ℱ{y(t)}, answer the following questions. X(f) is a "
                 "rectangle of height 1 over −20 ≤ f ≤ 20, and Y(f) is a rectangle of height 1 over "
                 "−10 ≤ f ≤ 10, as shown in the figures below.",
        "subs": [
            ["(a)", "Obtain and plot the respective spectra (in magnitude and phase) of "
                    "x<sub>d</sub>(t) = x(t − 1/40) and y<sub>d</sub>(t) = y(t − 1/20)."],
            ["(b)", "Obtain and plot the spectrum (in magnitude and phase) of the difference "
                    "x<sub>d</sub>(t) − y<sub>d</sub>(t)."],
        ],
    },
    40: {
        "title": "미분방정식 LTI 시스템",
        "intro": "Given the LTI system as d<sup>2</sup>y(t)/dt<sup>2</sup> + 3 dy(t)/dt + 2y(t) = "
                 "dx(t)/dt + 3x(t), answer the following questions.",
        "subs": [
            ["(a)", "Find the frequency response H(ω) ≡ Y(ω)/X(ω) of the LTI system."],
            ["(b)", "Find the impulse h(t) ≡ ℱ<sup>−1</sup>{H(ω)} of the LTI system."],
            ["(c)", "Exploiting the FT convolution property, find the output signal y(t) to the input "
                    "signal x(t) = 4 cos(t) + 4cos(3t)."],
        ],
    },
}
