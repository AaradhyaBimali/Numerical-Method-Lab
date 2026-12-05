import numpy as np

# ---- Settings ----
grid_size = 4          # 4 x 4 grid → interior points are u11, u12, u21, u22
max_iterations = 5000
tolerance = 0.0001
h = 1.0                 # spacing between grid points

# ---- Create the grid, starting with all zeros ----
u = np.zeros((grid_size, grid_size))

# ---- Set the boundary (edge) values ----
u[0, :] = 0        # bottom edge
u[-1, :] = 100     # top edge
u[:, 0] = 0        # left edge
u[:, -1] = 0       # right edge

# ---- Build the source term f(x, y) = 2xy at every point ----
f = np.zeros((grid_size, grid_size))

for i in range(grid_size):
    for j in range(grid_size):
        x = j * h    # column index → x position
        y = i * h    # row index    → y position
        f[i, j] = 2 * x * y

print("f (source term) grid:")
print(f)

# ---- Gauss-Seidel iteration ----
for iteration in range(max_iterations):

    max_change = 0

    for i in range(1, grid_size - 1):       # interior rows
        for j in range(1, grid_size - 1):   # interior cols

            old_value = u[i, j]

            u[i, j] = 0.25 * (u[i+1, j] + u[i-1, j] + u[i, j+1] + u[i, j-1]
                              - h**2 * f[i, j])

            change = abs(u[i, j] - old_value)
            if change > max_change:
                max_change = change

    if max_change < tolerance:
        print(f"\nConverged after {iteration + 1} iterations")
        break
else:
    print("Did not converge within max_iterations")

# ---- Result ----
print("\nFinal u grid:")
print(u)
print("\nInterior points:")
print(f"u11 = {u[1,1]:.4f}")
print(f"u12 = {u[1,2]:.4f}")
print(f"u21 = {u[2,1]:.4f}")
print(f"u22 = {u[2,2]:.4f}")
