# -*- coding: utf-8 -*-
"""종합과제4 문제 [27]–[44] 전사 모듈."""

PROBLEMS = {
    27: {
        "title": "샘플링/복원 (LPF만)",
        "intro": (
            "Consider a signal x(t) with its spectrum X(f) = {1, |f| &le; 20Hz; 0, otherwise}. "
            "Answer the following questions. "
            "(Use the ideal low-pass filter (LPF) with its frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "f<sub>s</sub> stands for the sampling frequency.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from its discrete-time samples after sampling of x(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(d)", "Given the sampling frequency f<sub>s</sub> = 20 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
        ],
    },
    "27-1": {
        "title": "샘플링/복원 (LPF 이득 T<sub>s</sub>)",
        "intro": (
            "Consider a signal x(t) with its spectrum X(f) = {1, |f| &le; 20Hz; 0, otherwise}. "
            "Answer the following questions. "
            "(Use the ideal low-pass filter (LPF) with its frequency response "
            "H<sub>LPF</sub>(f) = {T<sub>s</sub>, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "f<sub>s</sub> stands for the sampling frequency. "
            "Note T<sub>s</sub> = 1/f<sub>s</sub> stand for the sampling interval.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from its discrete-time samples after sampling of x(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(d)", "Given the sampling frequency f<sub>s</sub> = 20 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
        ],
    },
    28: {
        "title": "샘플링/복원 (anti-aliasing LPF 포함)",
        "intro": (
            "Consider a signal x(t) with its spectrum X(f) = {1, |f| &le; 20Hz; 0, otherwise}. "
            "Answer the following questions. "
            "(Use the ideal LPF with its frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "Moreover, use the ideal LPF with its frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for anti-aliasing filtering, prior to sampling. "
            "f<sub>s</sub> stands for the sampling frequency.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from its discrete-time samples after sampling of x(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
            ["(d)", "Given the sampling frequency f<sub>s</sub> = 20 Hz, plot the impulse-sampled signal's spectrum X̃(f) and the reconstructed signal's spectrum X̂(f)."],
        ],
    },
    29: {
        "title": "y(t)=x²(t) 샘플링/복원 (anti-aliasing 포함)",
        "intro": (
            "Consider a signal x(t) with its spectrum X(f) = {1, |f| &le; 20Hz; 0, otherwise}. "
            "Answer the following questions. "
            "(Use the ideal LPF with its frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "Moreover, use the ideal LPF with its frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for anti-aliasing filtering, prior to sampling. "
            "f<sub>s</sub> stands for the sampling frequency.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from its discrete-time samples after sampling of y(t) = x<sup>2</sup>(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum Ỹ(f) and the reconstructed signal's spectrum Ŷ(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum Ỹ(f) and the reconstructed signal's spectrum Ŷ(f)."],
        ],
    },
    "29-1": {
        "title": "y(t)=x²(t) 샘플링/복원 (LPF 이득 T<sub>s</sub>)",
        "intro": (
            "Consider a signal x(t) with its spectrum X(f) = {1, |f| &le; 20Hz; 0, otherwise}. "
            "Answer the following questions. "
            "(Use the ideal LPF with its frequency response "
            "H<sub>LPF</sub>(f) = {T<sub>s</sub>, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "f<sub>s</sub> stands for the sampling frequency. "
            "Note T<sub>s</sub> = 1/f<sub>s</sub> stand for the sampling interval.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from its discrete-time samples after sampling of y(t) = x<sup>2</sup>(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum Ỹ(f) and the reconstructed signal's spectrum Ŷ(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum Ỹ(f) and the reconstructed signal's spectrum Ŷ(f)."],
        ],
    },
    30: {
        "title": "z(t)=x(t)∗y(t) 샘플링/복원",
        "intro": (
            "Consider the signals x(t) and y(t) with their respective spectra X(f) and Y(f) below. "
            "Answer the following questions. "
            "X(f) = {1, |f| &le; 30 Hz; 0, otherwise} and Y(f) = {1, |f| &le; 40 Hz; 0, otherwise}. "
            "(Use the ideal LPF with the frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for reconstruction filtering from its discrete-time samples. "
            "Moreover, use the ideal LPF with the frequency response "
            "H<sub>LPF</sub>(f) = {1, |f| &le; f<sub>s</sub>/2; 0, otherwise} "
            "for anti-aliasing filtering, prior to sampling. "
            "f<sub>s</sub> stands for the sampling frequency.)"
        ),
        "subs": [
            ["(a)", "Find the minimum sampling frequency f<sub>smin</sub> for perfect reconstruction without any information loss from discrete-time samples after sampling of z(t) = x(t) ∗ y(t)."],
            ["(b)", "Given the sampling frequency f<sub>s</sub> = 80 Hz, plot the impulse-sampled signal's spectrum Z̃(f) and the reconstructed signal's spectrum Ẑ(f)."],
            ["(c)", "Given the sampling frequency f<sub>s</sub> = 40 Hz, plot the impulse-sampled signal's spectrum Z̃(f) and the reconstructed signal's spectrum Ẑ(f)."],
        ],
    },
    31: {
        "title": "Laplace 변환과 Fourier 변환",
        "intro": "Answer the following questions.",
        "subs": [
            ["(a)", "Find the Laplace transform of x(t) = e<sup>-t</sup>u(t) - e<sup>-3t</sup>u(t) and determine its Region of Convergence (ROC)."],
            ["(b)", "Use the Laplace transform in (a) to find the Fourier transform (i.e., spectrum) of the signal x(t) = e<sup>-t</sup>u(t) - e<sup>-3t</sup>u(t)."],
            ["(c)", "Find the Laplace transform of y(t) = e<sup>-t</sup>u(t) ∗ e<sup>-3t</sup>u(t) and determine its Region of Convergence (ROC)."],
            ["(d)", "Use the Laplace transform in (c) to find the Fourier transform (i.e., spectrum) of the signal y(t) = e<sup>-t</sup>u(t) ∗ e<sup>-3t</sup>u(t)."],
            ["(e)", "Find the Laplace transform of z(t) = e<sup>-t</sup>u(t) ∗ e<sup>t</sup>u(t) and determine its Region of Convergence (ROC)."],
            ["(f)", "Use the Laplace transform in (e) to find the Fourier transform (i.e., spectrum) of the signal z(t) = e<sup>-t</sup>u(t) ∗ e<sup>t</sup>u(t)."],
        ],
    },
    32: {
        "title": "ROC 구하기",
        "intro": "",
        "subs": [
            ["", "Find the Region of Convergence (ROC) of LT X(s) = 1/(s(s+1)<sup>3</sup>)."],
        ],
    },
    33: {
        "title": "역 Laplace 변환",
        "intro": "",
        "subs": [
            ["", "Find the inverse Laplace transform of LT X(s) = 1/(s(s+1)<sup>3</sup>)."],
        ],
    },
    34: {
        "title": "극점·영점 (s-평면)",
        "intro": "",
        "subs": [
            ["", "Find the poles and zeros of LT H(s) = ((s+1)(s-1))/(s(s+1)<sup>3</sup>) and plot them on the s-plane."],
        ],
    },
    35: {
        "title": "극점·영점 다이어그램",
        "intro": "",
        "subs": [
            ["", "Find the poles and zeros of H(s) = (s<sup>2</sup>+4s+8)/((s+1)(s<sup>2</sup>+6s+25)), and plot the pole-zero diagram on the s-plane."],
        ],
    },
    36: {
        "title": "역 Laplace 변환 (cos+sin 형태)",
        "intro": "",
        "subs": [
            ["", "Find the inverse Laplace transform of H(s) = (4s+20)/(s<sup>2</sup>+6s+25) in the form of Ae<sup>-αt</sup>cos(ω<sub>0</sub>t)u(t) + Be<sup>-αt</sup>sin(ω<sub>0</sub>t)u(t)."],
        ],
    },
    37: {
        "title": "역 Laplace 변환 (cos 위상 형태)",
        "intro": "",
        "subs": [
            ["", "Find the inverse Laplace transform of H(s) = (4s+20)/(s<sup>2</sup>+6s+25) in the form of Ae<sup>-αt</sup>cos(ω<sub>0</sub>t + θ)u(t)."],
        ],
    },
    38: {
        "title": "차분 신호의 Laplace 변환",
        "intro": "",
        "subs": [
            ["", "Given y(t) = x(t) - x(t - t<sub>0</sub>), express the Laplace transform Y(s) of y(t), with respect to the Laplace transform X(s) of x(t)."],
        ],
    },
    39: {
        "title": "램프 신호의 Laplace 변환",
        "intro": "Find the Laplace transforms of the following signals.",
        "subs": [
            ["(a)", "x(t) = tu(t)"],
            ["(b)", "y(t) = (t - t<sub>0</sub>)u(t - t<sub>0</sub>)"],
            ["(c)", "z(t) = tu(t - t<sub>0</sub>)"],
            ["(d)", "w(t) = (t - t<sub>0</sub>)u(t)"],
        ],
    },
    40: {
        "title": "감쇠 코사인의 Laplace 변환 증명",
        "intro": "",
        "subs": [
            ["", "Show e<sup>-αt</sup>cos(ω<sub>0</sub>t)u(t) ↔ (s+α)/((s+α)<sup>2</sup>+ω<sub>0</sub><sup>2</sup>). Use x(t)cos(ω<sub>0</sub>t) ↔ (1/2)[X(s - jω<sub>0</sub>) + X(s + jω<sub>0</sub>)] with x(t) = e<sup>-αt</sup>u(t)."],
        ],
    },
    41: {
        "title": "LTI 출력 (s-domain convolution)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t</sup>u(t) ↔ H(s) = 1/(s+1) and the input signal x(t) = e<sup>-3t</sup>u(t) ↔ X(s) = 1/(s+3). Find the output signal y(t) of the LTI system to the input signal x(t), using the s-domain approach (i.e., the LT convolution property)."],
        ],
    },
    42: {
        "title": "LTI 출력 (중근, s-domain convolution)",
        "intro": "",
        "subs": [
            ["", "Consider an LTI system with the impulse response h(t) = e<sup>-t</sup>u(t) ↔ H(s) = 1/(s+1) and the input signal x(t) = e<sup>-t</sup>u(t) ↔ X(s) = 1/(s+1). Find the output signal y(t) of the LTI system to the input signal x(t), using the s-domain approach (i.e., the LT convolution property)."],
        ],
    },
    43: {
        "title": "역 Laplace 변환",
        "intro": "",
        "subs": [
            ["", "Find the time-domain signal of the Laplace transform (s+2)/(s<sup>2</sup>+2s+5)."],
        ],
    },
    44: {
        "title": "역 Laplace 변환 (중근)",
        "intro": "",
        "subs": [
            ["", "Find the time-domain signal of the Laplace transform (s+4)/((s<sup>2</sup>+2s+5)<sup>2</sup>)."],
        ],
    },
}
