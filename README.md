# root_finder
Solves algebraic and transcendental equations using the bisection method. Enter an equation, bracketing interval, and tolerance or iteration count to get an estimated root, iterations used, and error bound. Results are visualized with Matplotlib in Jupyter; Newton–Raphson and secant methods are in progress.


A Python tool for finding roots of equations (values of x where f(x) = 0) with several numerical methods, and for visualising how each method closes in on the answer.

Methods
Method	Needs	Status
Bisection	a bracket [a, b] where f changes sign	Done
Newton-Raphson	a starting guess and the derivative f'(x)	In progress
Secant	two starting guesses	In progress


The plan is to run all three on the same equation and compare how fast each one converges.

What it does
Takes an equation you type, e.g. x**3 - x - 2
Takes the method's starting values (a bracket or guesses)
Stops on a tolerance (how accurate) or after a set number of rounds
Returns the estimated root and the rounds used
Saves each run so a Jupyter notebook can plot it
Setup
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
pip install sympy numpy matplotlib ipykernel jupyter
Run it
In the terminal: python bisection.py, then answer the prompts.
Open bisection.ipynb, select the .venv kernel, and run the cells in order.
The notebook reads last_run.json (written by step 1) and draws the graphs.

Run step 1 again, then rerun the plot cells, to see a new equation.

How each method works
Bisection (done)
Check that f(a) and f(b) have opposite signs. A continuous function must then cross zero between them.
Find the midpoint c = (a + b) / 2.
Compare the sign of f(a) with the sign of f(c):
Opposite signs: the root is in the left half, so set b = c.
Same sign: the root is in the right half, so set a = c.
Repeat. Each round halves the interval.

If f(a) and f(b) have the same sign, the program stops, because there is no guaranteed root in that interval.

After n rounds the error is at most (b - a) / 2^n, so the rounds needed for a tolerance are n ≥ log₂((b − a) / tol).

Newton-Raphson (in progress)

Start from a guess x₀. Draw the tangent line to the curve at that point and find where the tangent crosses zero. That crossing is the next guess:

x_(n+1) = x_n − f(x_n) / f'(x_n)
f(x_n): the height of the curve at the current guess
f'(x_n): the slope of the curve there
Dividing height by slope gives how far to step to reach zero along the tangent

It usually converges much faster than bisection, but it needs the derivative and fails if the slope is zero or the guess is poor.

Secant (in progress)

Like Newton-Raphson, but it replaces the derivative with the slope of the line through the last two guesses:

x_(n+1) = x_n − f(x_n) · (x_n − x_(n−1)) / (f(x_n) − f(x_(n−1)))

It needs two starting guesses instead of a derivative.

Method comparison
	Bisection	Newton-Raphson	Secant
Starting input	bracket [a, b]	one guess	two guesses
Needs derivative	No	Yes	No
Guaranteed to converge	Yes, if the bracket is valid	No	No
Speed	Slow, halves the error each round	Fast	Fast, slightly slower than Newton
Reading the graphs

Graph 1: the curve with each guess. The blue line is f(x). The horizontal grey line is zero, where roots live. Each dot is the guess from one round, and the star is the final answer. Early dots sit far from the root and later dots crowd around it.

Graph 2: the guess in each round.

x-axis: round number. y-axis: the guess made in that round.
The dashed line is the final estimated root.
Dots above the dashed line were guesses that were too high, and dots below were too low.
The line may zigzag at first and then flatten near the dashed line. This is convergence: the guesses are settling on the answer.
Comparing methods: a method that flattens in fewer rounds converges faster.
Tolerance and rounds

You can give a tolerance and let the program work out the rounds, or give the rounds and read off the error bound. For bisection:

You give	The program finds	Formula
tolerance	rounds needed	n ≥ log₂((b − a) / tol)
rounds	error bound	(b − a) / 2ⁿ
Example (bisection)
Input	Value
f(x)	x**2 - 2
a, b	1, 2
tolerance	0.001

Expected: root ≈ 1.41455 in 10 rounds. The true root is √2 ≈ 1.41421. The answer is not exact. The methods guarantee the answer is close enough, not that it equals the true root.

Limitations
Bisection needs a sign change and can't find a root where the curve only touches zero (e.g. x**2 at 0).
If a bracket holds several roots, bisection finds one of them.
Newton-Raphson and secant can diverge or jump to a different root from a poor starting guess.
Equations are parsed with sympy. Only run it on input you trust.
The notebook does not update live. Rerun the plot cells after each run.
Roadmap
[x] Bisection
[ ] Newton-Raphson
[ ] Secant method
[ ] One notebook comparing all three on the same function
[ ] Find a bracket automatically when none is given
