
def newton_raphson(f, df, x0, tol=1e-6, max_iter=100):
    """
    Perform Newton-Raphson optimization to find a root of f(x).
    
    Parameters:
        f: function, the function whose root is sought
        df: function, derivative of f
        x0: float, initial guess
        tol: float, tolerance for convergence
        max_iter: int, maximum number of iterations
        
    Returns:
        x: float, estimated root
    """
    x = x0
    for i in range(max_iter):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-12:
            raise ValueError("Derivative is too small.")
        x_new = x - fx / dfx
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    raise ValueError("Did not converge to a solution.")

p = lambda x: x**3 - 4*x**2 + 1
dp = lambda x: 3*x**2 - 8*x
root = newton_raphson(p, dp, x0=0.5)
print(f"Root found: {root}")
