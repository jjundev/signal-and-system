# 종합과제5 빈칸 검증: X4(N=4), Z8(N=8 zero-pad), X8(N=8 true), Z16(N=16 zero-pad)
import cmath, math

def x(n):  # x[n] = cos((2pi/8) n + pi/8)
    return math.cos((2*math.pi/8)*n + math.pi/8)

def dft(s):
    N = len(s)
    return [sum(s[n]*cmath.exp(-1j*2*math.pi/N*k*n) for n in range(N)) for k in range(N)]

def fmt(z, tol=1e-9):
    re = 0.0 if abs(z.real)<tol else z.real
    im = 0.0 if abs(z.imag)<tol else z.imag
    mag = abs(z)
    ph = 0.0 if mag<tol else math.degrees(cmath.phase(z))
    return f"{re:+.5f}{im:+.5f}j   |.|={mag:.5f}  ∠={ph:+.3f}°"

print("=== X4  (N=4, 4 samples) ===")
for k,v in enumerate(dft([x(n) for n in range(4)])):
    print(f"  X4[{k}] = {fmt(v)}")

print("=== Z8  (N=8, 4 samples + 4 zeros) ===")
for k,v in enumerate(dft([x(n) for n in range(4)]+[0]*4)):
    print(f"  Z8[{k}] = {fmt(v)}")

print("=== X8  (N=8, true 8 samples) ===")
for k,v in enumerate(dft([x(n) for n in range(8)])):
    print(f"  X8[{k}] = {fmt(v)}")

print("=== Z16 (N=16, 8 samples + 8 zeros) ===")
for k,v in enumerate(dft([x(n) for n in range(8)]+[0]*8)):
    print(f"  Z16[{k}] = {fmt(v)}")

print("=== closed-form numeric anchors ===")
print("  sqrt(2+sqrt2)  =", math.sqrt(2+math.sqrt(2)), " (=2cos(pi/8))")
print("  sqrt(4-2sqrt2) =", math.sqrt(4-2*math.sqrt(2)))
print("  1+sqrt2 =", 1+math.sqrt(2), "  sqrt2-1 =", math.sqrt(2)-1)
# Z16 odd-bin Dirichlet closed form check: S8(m)=(-1)^((m-1)/2) e^{j7pi m/16}/sin(pi m/16)
def S8(m):
    return sum(cmath.exp(1j*(math.pi/8)*m*n) for n in range(8))
for k in (1,3,5,7):
    val = 0.5*cmath.exp(1j*math.pi/8)*S8(2-k) + 0.5*cmath.exp(-1j*math.pi/8)*S8(-(2+k))
    print(f"  Z16[{k}] via S8-formula = {fmt(val)}")
