# Root Finder
Solves algebraic and transcendental equations using the bisection method. Enter an equation, bracketing interval, and tolerance or iteration count to get an estimated root, iterations used, and error bound. Results are visualized with Matplotlib in Jupyter; Newton–Raphson and secant methods are in progress.


A Python tool for approximating roots of equations—values of \(x\) where \(f(x)=0\)—using numerical methods. A Jupyter notebook visualizes the guesses each method makes as it approaches a root.

## Methods

| Method | Starting input | Status |
|---|---|---|
| Bisection | A bracket \([a,b]\) where \(f\) changes sign | Complete |
| Newton–Raphson | One initial guess and the derivative \(f'(x)\) | In progress |
| Secant | Two initial guesses | In progress |

The goal is to run all three methods on the same equation and compare how quickly they converge.

## Features

- Accepts an equation, such as `x**3 - x - 2`.
- Takes the starting values required by the selected method.
- Stops when it reaches a specified tolerance or iteration limit.
- Reports the estimated root and the number of rounds used.
- Saves run data so a Jupyter notebook can plot the results.

## Setup

Create and activate a virtual environment, then install the dependencies.

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install sympy numpy matplotlib ipykernel jupyter
```


## Run

1. Start the bisection program:

   ```bash
   python bisection.py
   ```

   Enter the requested values when prompted.

2. Open `bisection.ipynb`, select the `.venv` kernel, and run the notebook cells in order.

The notebook reads `last_run.json`, which is written by the program, and plots the results. To plot a new run, run `bisection.py` again and rerun the plotting cells.

## How the Methods Work

### Bisection — complete

Bisection requires a bracket \([a,b]\) where \(f(a)\) and \(f(b)\) have opposite signs. If \(f\) is continuous on the interval, this guarantees at least one root between \(a\) and \(b\).

Each round:

1. Find the midpoint: \(c=(a+b)/2\).
2. Check the signs of \(f(a)\) and \(f(c)\).
3. Keep the half-interval whose endpoints have opposite signs.

The interval is halved each round. If \(f(a)\) and \(f(b)\) have the same sign, the program stops because the bracket does not guarantee a root.

After \(n\) rounds, the interval width is \((b-a)/2^n\), which gives a conservative bound on the root’s location. To make the interval no wider than a tolerance `tol`, choose:

\[
n \ge \log_2\left(\frac{b-a}{\mathrm{tol}}\right)
\]

### Newton–Raphson — in progress

Newton–Raphson starts from a guess \(x_0\). At each round, it follows the tangent line at the current guess to estimate where that line crosses zero:

\[
x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}
\]

Here, \(f(x_n)\) is the function’s value at the current guess, and \(f'(x_n)\) is its slope. The method can converge quickly, but it requires a derivative and may fail if the slope is zero or the starting guess is unsuitable.

### Secant — in progress

The secant method estimates the derivative using the line through the two most recent guesses:

\[
x_{n+1}
=
x_n -
f(x_n)\frac{x_n-x_{n-1}}{f(x_n)-f(x_{n-1})}
\]

It uses two starting guesses and does not require a derivative. Like Newton–Raphson, it is not guaranteed to converge.

## Comparing the Methods

| Property | Bisection | Newton–Raphson | Secant |
|---|---|---|---|
| Starting input | Bracket \([a,b]\) | One guess | Two guesses |
| Requires a derivative | No | Yes | No |
| Convergence guarantee | Yes, if the bracket is valid and the function is continuous | No | No |
| Typical speed | Steady; halves the interval each round | Often fast near a root | Often fast; may be slower than Newton–Raphson |

## Reading the Graphs

**Function plot:** The blue curve is \(f(x)\), and the horizontal grey line marks zero. Dots show the guesses made during the run; the star marks the final estimate. As guesses cluster near the root, the method is converging.

**Guess-by-round plot:** The x-axis shows the round number, and the y-axis shows each guess. The dashed line marks the final estimated root. A method that settles near that line in fewer rounds converges faster for that run.

## Tolerance and Iterations

For bisection, you can specify a tolerance and calculate the required number of rounds, or specify the number of rounds and calculate an error bound.

| You provide | You calculate | Formula |
|---|---|---|
| Tolerance | Rounds needed | \(n \ge \log_2((b-a)/\mathrm{tol})\) |
| Rounds | Interval-width bound | \((b-a)/2^n\) |

## Example: Bisection

| Input | Value |
|---|---|
| \(f(x)\) | `x**2 - 2` |
| \(a,b\) | `1, 2` |
| Tolerance | `0.001` |

Expected estimate: approximately `1.41455` after 10 rounds. The exact root is \(\sqrt{2}\approx1.41421\). Numerical methods return estimates; the tolerance controls how close the result is expected to be.

## Limitations

- Bisection requires a sign-changing bracket. It cannot find a root where the function only touches zero, such as \(f(x)=x^2\) at \(x=0\).
- If a bracket contains multiple roots, bisection finds a root in the bracket but does not select a particular one.
- Newton–Raphson and the secant method can diverge or approach a different root if the starting guesses are unsuitable.
- Equations are parsed with SymPy. Only enter expressions you trust.
- The notebook does not update automatically; rerun its plotting cells after each program run.

## Roadmap

- [x] Bisection
- [ ] Newton–Raphson
- [ ] Secant method
- [ ] Compare all three methods on the same function
- [ ] Find a bracket automatically when none is provided[ ] Find a bracket automatically when none is given
