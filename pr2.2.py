import math
x = -4.5
y = 0.75e-4  # 0.75 * 10^(-4)
z = -0.845e2  # -0.845 * 10^2 = -84.5

cube_root = (9 + (x - y) ** 2) ** (1/3)
denominator = x**2 + y**2 + 2
frac = cube_root / denominator

exp_part = math.exp(abs(x - y))
tan_cubed = math.tan(z) ** 3

s = frac - exp_part * tan_cubed
print(f"Результат: s = {s:.6f}")