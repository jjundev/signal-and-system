# -*- coding: utf-8 -*-
"""종합과제 5 문제 라이브러리 (전 39문항).

구조: {num: {"title", "intro", "subs":[[label,text],...]}}
- 단일문항: subs = [["", "문제 전문"]]  (점수 15)
- 다중문항: intro = 공통 도입, subs = [["(a)",...],...]  (점수 10×n)
- 그림 부착은 build 스크립트의 FIGMAP 에서 (num) -> figs_jonghap5/*.png 로 연결.

검증: 모든 식·계수·그림은 종합과제5.pdf 300-DPI 렌더에서 직접 판독.
"""

# 공통 문구 ----------------------------------------------------------------
_DECOMP = ("Decompose the solution into the zero-input response and zero-state "
           "response (also the transient part and steady-state part).")
_IC1 = "Assume the initial condition y(0) = 5."
_IC2 = "Assume the initial conditions y<sup>(1)</sup>(0) = 4 and y(0) = 2."
_TF_TASK = ("Find the transfer function of the system. Then, determine the poles and "
            "zeros of the system and plot the pole-zero diagram on the s-plane. "
            "Finally, find the frequency response of the system.")
_BIBO_TASK = ("Check the BIBO (bounded-input bounded-output) stability of the system "
              "by giving an appropriate evidence.")
_CKT_TASK = ("Find the transfer function H(s) of the system given by the above circuit, "
             "in order to produce the output y(t) in response to the input x(t). "
             "(Hint: Use the s-variable impedance and the LTs of signals, and then use "
             "the dc analysis techniques.) Then, determine the poles and zeros of the system.")


def _ode1(inp):
    return (f"Consider an LTI system defined as dy(t)/dt + 2y(t) = 4x(t). Find the "
            f"system output y(t) to the system input x(t) = {inp}. {_DECOMP} {_IC1}")


def _ode2(coef, inp):
    return (f"Consider an LTI system defined as {coef}. Find the system output y(t) to "
            f"the system input x(t) = {inp}. {_DECOMP} {_IC2}")


_S2A = "d<sup>2</sup>y(t)/dt<sup>2</sup> + 3 dy(t)/dt + 2y(t) = dx(t)/dt + 4x(t)"
_S2B = "d<sup>2</sup>y(t)/dt<sup>2</sup> + 4 dy(t)/dt + 8y(t) = dx(t)/dt - 4x(t)"


PROBLEMS = {
    # ---- A. LTI ODE 시간응답 (1차) -------------------------------------
    1: {"title": "1차 ODE 시간응답 (입력 u(t))", "intro": "",
        "subs": [["", _ode1("u(t)")]]},
    2: {"title": "1차 ODE 시간응답 (입력 e<sup>-t</sup>u(t))", "intro": "",
        "subs": [["", _ode1("e<sup>-t</sup>u(t)")]]},
    3: {"title": "1차 ODE 시간응답 (입력 e<sup>-2t</sup>u(t))", "intro": "",
        "subs": [["", _ode1("e<sup>-2t</sup>u(t)")]]},
    4: {"title": "1차 ODE 시간응답 (입력 cos(2t)u(t))", "intro": "",
        "subs": [["", _ode1("cos(2t) u(t)")]]},
    5: {"title": "1차 ODE 시간응답 (입력 e<sup>-2t</sup>cos(2t)u(t))", "intro": "",
        "subs": [["", _ode1("e<sup>-2t</sup> cos(2t) u(t)")]]},

    # ---- A. LTI ODE 시간응답 (2차, 실근) -------------------------------
    6: {"title": "2차 ODE 시간응답 (입력 u(t))", "intro": "",
        "subs": [["", _ode2(_S2A, "u(t)")]]},
    7: {"title": "2차 ODE 시간응답 (입력 e<sup>-t</sup>u(t))", "intro": "",
        "subs": [["", _ode2(_S2A, "e<sup>-t</sup>u(t)")]]},
    8: {"title": "2차 ODE 시간응답 (입력 e<sup>-4t</sup>u(t))", "intro": "",
        "subs": [["", _ode2(_S2A, "e<sup>-4t</sup>u(t)")]]},
    9: {"title": "2차 ODE 시간응답 (입력 e<sup>-t</sup>cos(2t)u(t))", "intro": "",
        "subs": [["", _ode2(_S2A, "e<sup>-t</sup> cos(2t) u(t)")]]},

    # ---- A. LTI ODE 시간응답 (2차, 복소근) -----------------------------
    10: {"title": "2차 ODE 시간응답 (복소근, 입력 u(t))", "intro": "",
         "subs": [["", _ode2(_S2B, "u(t)")]]},
    11: {"title": "2차 ODE 시간응답 (복소근, 입력 e<sup>-2t</sup>u(t))", "intro": "",
         "subs": [["", _ode2(_S2B, "e<sup>-2t</sup>u(t)")]]},
    12: {"title": "2차 ODE 시간응답 (복소근, 입력 cos(2t)u(t))", "intro": "",
         "subs": [["", _ode2(_S2B, "cos(2t) u(t)")]]},

    # ---- B. 전달함수·극영점·주파수응답 ---------------------------------
    13: {"title": "전달함수·극영점·주파수응답", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 3 dy(t)/dt + 2y(t) = dx(t)/dt - 2x(t). " + _TF_TASK]]},
    14: {"title": "전달함수·극영점·주파수응답", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "- 3 dy(t)/dt + 2y(t) = dx(t)/dt - 2x(t). " + _TF_TASK]]},
    15: {"title": "전달함수·극영점·주파수응답", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 2 dy(t)/dt + 10y(t) = dx(t)/dt + 4x(t). " + _TF_TASK]]},
    16: {"title": "전달함수·극영점·주파수응답", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "- 4 dy(t)/dt + 8y(t) = dx(t)/dt + 4x(t). " + _TF_TASK]]},
    17: {"title": "전달함수·극영점·주파수응답", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 9y(t) = dx(t)/dt + 4x(t). " + _TF_TASK]]},
    18: {"title": "회로 전달함수·극영점 (R-C-L 직렬)", "intro": "Consider the following circuit:",
         "subs": [["", _CKT_TASK]]},
    19: {"title": "회로 전달함수·극영점 (R-L-C 직렬)", "intro": "Consider the following circuit:",
         "subs": [["", _CKT_TASK]]},

    # ---- C. BIBO 안정성·극 위치 ----------------------------------------
    20: {"title": "BIBO 안정 조건 서술", "intro": "",
         "subs": [["", "State the condition that an LTI system is BIBO "
                   "(bounded-input bounded-output) stable."]]},
    21: {"title": "BIBO 안정성 판정", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 3 dy(t)/dt + 2y(t) = dx(t)/dt + 4x(t). " + _BIBO_TASK]]},
    22: {"title": "BIBO 안정성 판정", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 2 dy(t)/dt + 10y(t) = dx(t)/dt - 4x(t). " + _BIBO_TASK]]},
    23: {"title": "BIBO 안정성 판정", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "- 4 dy(t)/dt + 8y(t) = dx(t)/dt + 4x(t). " + _BIBO_TASK]]},
    24: {"title": "BIBO 안정성 판정 (무감쇠)", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>2</sup>y(t)/dt<sup>2</sup> "
                   "+ 4y(t) = dx(t)/dt + 4x(t). " + _BIBO_TASK]]},
    25: {"title": "BIBO 안정성 판정 (4차)", "intro": "",
         "subs": [["", "Consider an LTI system defined as d<sup>4</sup>y(t)/dt<sup>4</sup> "
                   "+ 8 d<sup>2</sup>y(t)/dt<sup>2</sup> + 16y(t) = dx(t)/dt + 4x(t). "
                   + _BIBO_TASK]]},
    26: {"title": "회로 전달함수 + 극영점·임펄스응답 (R 가변)",
         "intro": "Consider the following circuit (R is adjusted from 0 to ∞):",
         "subs": [["", "Find the transfer function H(s) of the system given by the above "
                   "circuit, in order to produce the output y(t) in response to the input "
                   "x(t). (Hint: Use the s-variable impedance and the LTs of signals, and "
                   "then use the dc analysis techniques.) Then, determine the poles and "
                   "zeros of the system, plot the pole-zero diagram on the s-plane and "
                   "state the behavior of the corresponding impulse response by adjusting "
                   "the value of R from 0 to infinity."]]},
    27: {"title": "2차 시스템 극의 효과", "intro": "",
         "subs": [["", "Given two poles of a 2nd-order LTI system as p<sub>1,2</sub> = "
                   "-σ<sub>0</sub> ± jω<sub>0</sub> (σ<sub>0</sub>, ω<sub>0</sub> > 0), "
                   "state the effects of changing σ<sub>0</sub> and ω<sub>0</sub>, "
                   "respectively."]]},

    # ---- D. DTFT -------------------------------------------------------
    28: {"title": "DTFT 동기", "intro": "",
         "subs": [["", "State the motivation for the DTFT (discrete-time Fourier transform)."]]},
    29: {"title": "DTFT 정의", "intro": "",
         "subs": [["", "Give the definition of the DTFT (discrete-time Fourier transform)."]]},
    30: {"title": "샘플링과 DTFT (에일리어싱)",
         "intro": "Suppose we obtain the DT signals x<sub>1</sub>[n], x<sub>2</sub>[n], "
                  "x<sub>3</sub>[n] by sampling the CT signal x(t) with the following "
                  "spectrum X(f):",
         "subs": [["", "Plot the DTFTs of x<sub>1</sub>[n], x<sub>2</sub>[n], "
                   "x<sub>3</sub>[n] obtained at the respective sampling rates of "
                   "f<sub>s</sub> = 20, 40, 80 Hz, respectively."]]},
    31: {"title": "역 DTFT", "intro": "Consider the following DTFT spectrum X(Ω):",
         "subs": [["", "Find the inverse DTFT x[n] of the spectrum X(Ω) shown above. "
                   "(Hint: Use the CTFT Table.)"]]},
    32: {"title": "DTFT: 변조 x[n]cos(Ω<sub>0</sub>n)",
         "intro": "Find and plot the DTFT of y[n] = x[n] cos(Ω<sub>0</sub>n). Assume x[n] "
                  "has the following DTFT spectrum X(Ω):",
         "subs": [["(a)", "Ω<sub>0</sub> = π/8, B = π/4"],
                  ["(b)", "Ω<sub>0</sub> = π/4, B = π/4"],
                  ["(c)", "Ω<sub>0</sub> = 3π/4, B = π/4"],
                  ["(d)", "Ω<sub>0</sub> = π, B = π/4"],
                  ["(e)", "In the above cases, identify the case(s) where spectrum aliasing "
                   "occurs. Then, provide condition(s) for avoiding such aliasing."]]},
    33: {"title": "DTFT: 제곱 x<sup>2</sup>[n]",
         "intro": "Find and plot the DTFT of z[n] = x<sup>2</sup>[n]. Assume x[n] has the "
                  "following DTFT spectrum X(Ω):",
         "subs": [["(a)", "B = π/4"],
                  ["(b)", "B = π/2"],
                  ["(c)", "B = 3π/4"],
                  ["(d)", "In the above cases, identify the case(s) where spectrum aliasing "
                   "occurs. Then, provide proper condition(s) for avoiding such aliasing."]]},
    34: {"title": "DTFT: 곱 x[n]·y[n]",
         "intro": "Consider two DT signals x[n] and y[n] with their respective DTFTs X(Ω) "
                  "and Y(Ω) as follows:",
         "subs": [["", "Find and plot the DTFT of z[n] = x[n] · y[n]."]]},

    # ---- E. DFT · DT LTI 시스템 ----------------------------------------
    35: {"title": "DFT 정의·물리적 의미", "intro": "",
         "subs": [["", "Give the definition of the DFT (discrete Fourier transform) and "
                   "its physical meaning."]]},
    36: {"title": "샘플링→DFT 오차 분석", "intro": "",
         "subs": [["", "Consider all the steps from the sampling of a CT signal to "
                   "obtaining the corresponding DFT points. List all the types of errors "
                   "that may occur through such steps, and provide reasonable solution(s) "
                   "to the respective errors."]]},
    37: {"title": "DT LTI 차분시스템 주파수응답", "intro": "",
         "subs": [["", "Consider a DT LTI system given by the following difference equation "
                   "as y[n] + 2y[n-1] + y[n-2] = x[n] - x[n-1]. Find the frequency response "
                   "H(Ω) = Y(Ω)/X(Ω), the magnitude response |H(Ω)| and the phase response "
                   "∠H(Ω)."]]},
    38: {"title": "DT LTI 정현파 입력 출력",
         "intro": "Consider the DT LTI system given in Problem [37] "
                  "(y[n] + 2y[n-1] + y[n-2] = x[n] - x[n-1]). Find the output signal y[n] "
                  "to a sinusoidal input x[n] = 2 cos(Ω<sub>0</sub>n + π/4).",
         "subs": [["(a)", "Ω<sub>0</sub> = 0"],
                  ["(b)", "Ω<sub>0</sub> = π/4"],
                  ["(c)", "Ω<sub>0</sub> = π/2"],
                  ["(d)", "Ω<sub>0</sub> = 3π/4"]]},
    39: {"title": "DT LTI 출력 스펙트럼",
         "intro": "Consider the DT LTI system given in Problem [37] "
                  "(y[n] + 2y[n-1] + y[n-2] = x[n] - x[n-1]). Its input x[n] has the "
                  "following spectrum X(Ω):",
         "subs": [["", "Find the output spectrum Y(Ω) of the system to the input x[n] "
                   "whose spectrum X(Ω) is shown above."]]},
}
