"""
Step-by-step solution generator for derivatives and integrals.
Tracks rule applications to provide educational output.
"""
from typing import Optional
from sympy import (
    Symbol, Expr, latex, Add, Mul, Pow, 
    sin, cos, tan, cot, sec, csc,
    exp, log, Function, Derivative, Integral,
    simplify, expand, factor
)


class StepTracker:
    """Tracks steps during symbolic computation."""
    
    def __init__(self):
        self.steps: list[dict] = []
    
    def add_step(self, rule: str, expression: Expr):
        """Add a step to the solution."""
        self.steps.append({
            "rule": rule,
            "expression": str(expression),
            "expression_latex": latex(expression)
        })
    
    def get_steps(self) -> list[dict]:
        """Return all recorded steps."""
        return self.steps


def identify_derivative_rule(expr: Expr, var: Symbol) -> str:
    """Identify which derivative rule should be applied."""
    if expr.is_constant():
        return "Constant Rule"
    
    if expr == var:
        return "Power Rule (n=1)"
    
    if isinstance(expr, Pow):
        base, exp_part = expr.as_base_exp()
        if base == var and exp_part.is_constant():
            return f"Power Rule (n={exp_part})"
        elif base == var:
            return "Generalized Power Rule"
        elif exp_part.has(var):
            return "Exponential/Logarithmic Differentiation"
    
    if isinstance(expr, Mul):
        # Check for chain rule vs product rule
        factors = expr.as_ordered_factors()
        if len(factors) > 1:
            var_factors = [f for f in factors if f.has(var)]
            if len(var_factors) > 1:
                return "Product Rule"
            else:
                return "Constant Multiple Rule"
    
    if isinstance(expr, Add):
        return "Sum/Difference Rule"
    
    if isinstance(expr, Function):
        func_name = expr.func.__name__
        inner = expr.args[0] if expr.args else None
        
        if inner and inner != var and inner.has(var):
            return f"Chain Rule ({func_name})"
        
        trig_funcs = {'sin', 'cos', 'tan', 'cot', 'sec', 'csc'}
        if func_name in trig_funcs:
            return f"Trigonometric Derivative ({func_name})"
        
        inverse_trig = {'asin', 'acos', 'atan', 'acot', 'asec', 'acsc'}
        if func_name in inverse_trig:
            return f"Inverse Trig Derivative ({func_name})"
        
        if func_name in ('exp', 'log', 'ln'):
            return f"{'Exponential' if func_name == 'exp' else 'Logarithmic'} Derivative"
    
    return "Differentiation"


def identify_integration_technique(expr: Expr, var: Symbol) -> str:
    """Identify which integration technique is being used."""
    if expr.is_constant():
        return "Constant Integration"
    
    if expr == var:
        return "Power Rule Integration"
    
    if isinstance(expr, Pow):
        base, exp_part = expr.as_base_exp()
        if base == var and exp_part.is_constant():
            if exp_part == -1:
                return "Logarithmic Integration"
            return f"Power Rule Integration (n={exp_part})"
    
    if isinstance(expr, Add):
        return "Sum/Difference Rule"
    
    if isinstance(expr, Mul):
        factors = expr.as_ordered_factors()
        const_factors = [f for f in factors if not f.has(var)]
        if const_factors:
            return "Constant Factor Rule"
        return "Integration by Parts (or Substitution)"
    
    if isinstance(expr, Function):
        func_name = expr.func.__name__
        if func_name in ('sin', 'cos', 'tan', 'sec', 'csc', 'cot'):
            return f"Trigonometric Integration ({func_name})"
        if func_name == 'exp':
            return "Exponential Integration"
        if func_name == 'log':
            return "Logarithmic Integration"
    
    return "Integration"


def generate_derivative_steps(
    original_expr: Expr, 
    result_expr: Expr, 
    var: Symbol,
    order: int = 1
) -> list[dict]:
    """
    Generate step-by-step solution for differentiation.
    """
    steps = []
    
    # Step 1: Show the derivative notation
    derivative_notation = Derivative(original_expr, var, order)
    steps.append({
        "rule": f"Take the {'nth-order ' if order > 1 else ''}derivative",
        "expression": str(derivative_notation),
        "expression_latex": latex(derivative_notation)
    })
    
    # Step 2: Identify the main rule
    main_rule = identify_derivative_rule(original_expr, var)
    steps.append({
        "rule": f"Apply {main_rule}",
        "expression": f"d/d{var}[{original_expr}]",
        "expression_latex": latex(Derivative(original_expr, var))
    })
    
    # Step 3: Show breakdown for composite expressions
    if isinstance(original_expr, Add):
        steps.append({
            "rule": "Differentiate each term separately",
            "expression": " + ".join([f"d/d{var}[{term}]" for term in original_expr.args]),
            "expression_latex": latex(Add(*[Derivative(term, var) for term in original_expr.args]))
        })
    elif isinstance(original_expr, Mul):
        factors = original_expr.as_ordered_factors()
        if len(factors) == 2 and all(f.has(var) for f in factors):
            u, v = factors
            steps.append({
                "rule": "Product Rule: d/dx[u·v] = u'·v + u·v'",
                "expression": f"Let u = {u}, v = {v}",
                "expression_latex": f"u = {latex(u)}, v = {latex(v)}"
            })
    
    # Step 4: Show the result
    simplified = simplify(result_expr)
    steps.append({
        "rule": "Simplify",
        "expression": str(simplified),
        "expression_latex": latex(simplified)
    })
    
    return steps


def generate_integral_steps(
    original_expr: Expr,
    result_expr: Expr,
    var: Symbol,
    lower: Optional[Expr] = None,
    upper: Optional[Expr] = None
) -> list[dict]:
    """
    Generate step-by-step solution for integration.
    """
    steps = []
    is_definite = lower is not None and upper is not None
    
    # Step 1: Show the integral notation
    if is_definite:
        integral_notation = Integral(original_expr, (var, lower, upper))
    else:
        integral_notation = Integral(original_expr, var)
    
    steps.append({
        "rule": f"Set up the {'definite' if is_definite else 'indefinite'} integral",
        "expression": str(integral_notation),
        "expression_latex": latex(integral_notation)
    })
    
    # Step 2: Identify the technique
    technique = identify_integration_technique(original_expr, var)
    steps.append({
        "rule": f"Apply {technique}",
        "expression": str(original_expr),
        "expression_latex": latex(original_expr)
    })
    
    # Step 3: Show breakdown for sum
    if isinstance(original_expr, Add):
        steps.append({
            "rule": "Integrate each term separately",
            "expression": " + ".join([f"∫{term}d{var}" for term in original_expr.args]),
            "expression_latex": latex(Add(*[Integral(term, var) for term in original_expr.args]))
        })
    
    # Step 4: Show antiderivative
    if not is_definite:
        steps.append({
            "rule": "Antiderivative (+ C)",
            "expression": f"{result_expr} + C",
            "expression_latex": latex(result_expr) + " + C"
        })
    else:
        # For definite integrals, show evaluation
        steps.append({
            "rule": "Find antiderivative F(x)",
            "expression": str(result_expr),
            "expression_latex": latex(result_expr)
        })
        steps.append({
            "rule": f"Evaluate F({upper}) - F({lower})",
            "expression": f"[{result_expr}]_{{{lower}}}^{{{upper}}}",
            "expression_latex": f"\\left[{latex(result_expr)}\\right]_{{{latex(lower)}}}^{{{latex(upper)}}}"
        })
    
    return steps
