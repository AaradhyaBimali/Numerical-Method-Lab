# Numerical Methods Lab

Python implementations of common numerical methods, written for the Numerical
Methods lab course.

## Programs

| File | Method |
|---|---|
| [`gauss_elimination.py`](gauss_elimination.py) | Gauss elimination |
| [`gauss_legendre.py`](gauss_legendre.py) | Gauss–Legendre quadrature |
| [`trapezoidal_rule.py`](trapezoidal_rule.py) | Trapezoidal rule |
| [`simpson_1_3.py`](simpson_1_3.py) | Simpson's 1/3 rule |
| [`simpson_3_8.py`](simpson_3_8.py) | Simpson's 3/8 rule |
| [`booles.py`](booles.py) | Boole's rule |
| [`rk4_first_order.py`](rk4_first_order.py) | Runge–Kutta 4th order (first-order ODE) |
| [`rk4_second_order.py`](rk4_second_order.py) | Runge–Kutta 4th order (second-order ODE) |
| [`rk4_system_of_ode.py`](rk4_system_of_ode.py) | RK4 for a system of ODEs |
| [`laplace.py`](laplace.py) | Laplace equation solver |
| [`poisson.py`](poisson.py) | Poisson equation solver |

## Requirements

```bash
python3 -m pip install numpy
```

## Usage

Run any script directly:

```bash
python3 gauss_elimination.py
```

Each script prints its inputs and results to the terminal.

## License

MIT
