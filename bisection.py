import math
import sympy as sp
import json

x = sp.symbols("x")

def make_function(expr):
    return sp.lambdify(x, sp.sympify(expr), "numpy")

def sign_check(v):
    """Return -1, 0 or 1 depending on the sign of v."""
    if v < 0:
        return -1
    elif v > 0:
        return 1
    return 0


def midpoint(a, b):
    return (a + b) / 2


def iterations_needed(a, b, tol):
    """Rounds n such that n >= log2((b - a) / tol)."""
    return max(1, math.ceil(math.log2((b - a) / tol)))


def error_bound(a, b, n):
    """Error after n rounds: (b - a) / 2**n."""
    return (b - a) / 2**n


def bisect(f, a, b, tol=None, n=None, history=None):
    if tol is None and n is None:
        raise ValueError("Give either a tolerance or a number of rounds")

    if a > b:
        a, b = b, a

    # Checks before the loop
    if sign_check(f(a)) * sign_check(f(b)) > 0:
        print("Stop: no guaranteed root in [a, b]")
        return None
    if f(a) == 0:
        return a
    if f(b) == 0:
        return b

    # If rounds weren't given, work them out from the tolerance
    if n is None:
        n = iterations_needed(a, b, tol)

    # The loop: halve the interval, keep the half with the sign change
    for _ in range(n):
        c = midpoint(a, b)
        if history is not None:
            history.append((a, b, c))
        if f(c) == 0:
            return c
        if sign_check(f(a)) * sign_check(f(c)) < 0:
            b = c
        else:
            a = c

    return midpoint(a, b)

def get_inputs():
    expr = input("Enter f(x) (e.g. x**3 - x - 2): ")
    a = float(input("Start of interval (a): "))
    b = float(input("End of interval (b): "))

    tol_text = input("Tolerance (e.g. 1e-6), or press Enter to give rounds instead: ")
    if tol_text.strip():
        tol = float(tol_text)
        n = None
    else:
        tol = None
        n = int(input("Number of rounds: "))

    return expr, a, b, tol, n



if __name__ == "__main__":
    expr, a, b, tol, n = get_inputs()
    f = make_function(expr)
    steps = []
    root = bisect(f, a, b, tol=tol, n=n, history=steps)
    print("Estimated root:", root)
    print("Estimated root:", root)
    print("Rounds used:", len(steps))

    with open("last_run.json", "w") as file:
        json.dump({"expr": expr, "a": a, "b": b,
                   "root": root, "steps": steps}, file)
