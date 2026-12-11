import numpy as np

h = 0.5
x = np.arange(0, 2 + h, h)
y = np.exp(-x)

trap = (h/2) * (y[0] + 2*sum(y[1:-1]) + y[-1])
exact = 1 - np.exp(-2)

print("Trapezoidal:", round(trap, 4))
print("Exact:", round(exact, 4))
print("Error:", round(abs(trap - exact), 4))