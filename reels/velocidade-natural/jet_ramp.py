import numpy as np, json, sys
D = 8.5   # duração útil do clipe (s)
SLOW = 0.6
TURNS = [(0.95, 1.6), (2.7, 3.35), (4.4, 6.0), (7.15, 7.65)]
R = 0.22  # rampa (s)
def speed(t):
    s = 1.0
    for a, b in TURNS:
        if a - R <= t <= b + R:
            if t < a: w = 0.5 - 0.5 * np.cos(np.pi * (t - (a - R)) / R)
            elif t > b: w = 0.5 + 0.5 * np.cos(np.pi * (t - b) / R)
            else: w = 1.0
            s = min(s, 1.0 - (1.0 - SLOW) * w)
    return s
# saída a 120 fps: avança no tempo da fonte com passo speed/120
src, t = [], 0.0
while t < D:
    src.append(t); t += speed(t) / 120
json.dump(src, open(sys.argv[1], "w"))
print(len(src) / 120, "s de saída")
# pedaços de áudio (fonte) com tempo médio, para atempo
pieces, a = [], 0.0
grid = np.arange(0, D + 1e-9, 0.1)
for i in range(len(grid) - 1):
    pieces.append((round(grid[i], 3), round(grid[i + 1], 3), round(float(np.mean([speed(x) for x in np.linspace(grid[i], grid[i + 1], 5)])), 3)))
json.dump(pieces, open(sys.argv[2], "w"))
