"""
Core CAS (Computer Algebra System) engine wrapping SymPy.
Provides high-level methods for derivatives, integrals, and analysis.
"""
from typing import Optional, Union
from sympy import (
    Symbol, Expr, latex, diff, integrate, simplify,
    expand, factor, trigsimp, collect, limit, series,
    oo, symbols, sympify, N
)
from sympy.core.numbers import Float

from .parser import parse_expression, expression_to_latex, get_symbol
from .steps import generate_derivative_steps, generate_integral_steps


class CASEngine:
    """
    Computer Algebra System engine for symbolic mathematics.
    """
    
    def __init__(self, timeout: int = 30):
        self.timeout = timeout
    
    def differentiate(
        self,
        expr_str: str,
        var: str = "x",
        order: int = 1,
        show_steps: bool = True
    ) -> dict:
        """
        Compute the derivative of an expression.
        
        Args:
            expr_str: Expression to differentiate
            var: Variable to differentiate with respect to
            order: Order of derivative (nth derivative)
            show_steps: Whether to generate step-by-step solution
            
        Returns:
            Dictionary with input, result, LaTeX, and steps
        """
        try:
            expr, free_vars = parse_expression(expr_str)
            symbol = get_symbol(var)
            
            # Compute derivative
            result = diff(expr, symbol, order)
            result_simplified = simplify(result)
            
            # Generate steps if requested
            steps = []
            if show_steps:
                steps = generate_derivative_steps(expr, result_simplified, symbol, order)
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result_simplified),
                "result_latex": expression_to_latex(result_simplified),
                "steps": steps,
                "alternative_forms": self._get_alternative_forms(result_simplified)
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def partial_derivative(
        self,
        expr_str: str,
        variables: list[str],
        show_steps: bool = True
    ) -> dict:
        """
        Compute partial derivatives with respect to multiple variables.
        
        Args:
            expr_str: Expression to differentiate
            variables: List of variables to differentiate with respect to (in order)
            show_steps: Whether to generate step-by-step solution
        """
        try:
            expr, free_vars = parse_expression(expr_str)
            
            steps = []
            current_expr = expr
            
            for var in variables:
                symbol = get_symbol(var)
                prev_expr = current_expr
                current_expr = diff(current_expr, symbol)
                
                if show_steps:
                    steps.append({
                        "rule": f"Differentiate with respect to {var}",
                        "expression": str(current_expr),
                        "expression_latex": expression_to_latex(current_expr)
                    })
            
            result = simplify(current_expr)
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result),
                "result_latex": expression_to_latex(result),
                "steps": steps,
                "alternative_forms": self._get_alternative_forms(result)
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def integrate_expr(
        self,
        expr_str: str,
        var: str = "x",
        show_steps: bool = True
    ) -> dict:
        """
        Compute the indefinite integral of an expression.
        """
        try:
            expr, free_vars = parse_expression(expr_str)
            symbol = get_symbol(var)
            
            result = integrate(expr, symbol)
            result_simplified = simplify(result)
            
            steps = []
            if show_steps:
                steps = generate_integral_steps(expr, result_simplified, symbol)
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result_simplified),
                "result_latex": expression_to_latex(result_simplified),
                "steps": steps,
                "alternative_forms": self._get_alternative_forms(result_simplified)
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def definite_integral(
        self,
        expr_str: str,
        var: str = "x",
        lower: str = "0",
        upper: str = "1",
        show_steps: bool = True
    ) -> dict:
        """
        Compute a definite integral with specified bounds.
        """
        try:
            expr, _ = parse_expression(expr_str)
            symbol = get_symbol(var)
            
            # Parse bounds
            lower_expr, _ = parse_expression(lower)
            upper_expr, _ = parse_expression(upper)
            
            # Compute definite integral
            result = integrate(expr, (symbol, lower_expr, upper_expr))
            
            # Try to get numerical value if result is symbolic
            numeric_value = None
            try:
                numeric_value = float(N(result))
            except (TypeError, ValueError):
                pass
            
            steps = []
            if show_steps:
                # Get antiderivative for step-by-step
                antiderivative = integrate(expr, symbol)
                steps = generate_integral_steps(expr, antiderivative, symbol, lower_expr, upper_expr)
            
            response = {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result),
                "result_latex": expression_to_latex(result),
                "steps": steps,
                "bounds": {
                    "lower": str(lower_expr),
                    "upper": str(upper_expr)
                }
            }
            
            if numeric_value is not None:
                response["numeric_value"] = numeric_value
            
            return response
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def simplify_expr(
        self,
        expr_str: str,
        method: str = "simplify"
    ) -> dict:
        """
        Simplify an expression using various methods.
        """
        try:
            expr, _ = parse_expression(expr_str)
            
            methods = {
                "simplify": simplify,
                "expand": expand,
                "factor": factor,
                "trigsimp": trigsimp,
                "collect": lambda e: collect(e, e.free_symbols.pop() if e.free_symbols else e)
            }
            
            func = methods.get(method, simplify)
            result = func(expr)
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result),
                "result_latex": expression_to_latex(result),
                "method": method
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def compute_limit(
        self,
        expr_str: str,
        var: str = "x",
        point: str = "0",
        direction: str = "+-"
    ) -> dict:
        """
        Compute the limit of an expression.
        """
        try:
            expr, _ = parse_expression(expr_str)
            symbol = get_symbol(var)
            
            # Parse the point
            if point.lower() in ('inf', 'infinity', 'oo'):
                point_expr = oo
            elif point.lower() in ('-inf', '-infinity', '-oo'):
                point_expr = -oo
            else:
                point_expr, _ = parse_expression(point)
            
            # Compute limit
            result = limit(expr, symbol, point_expr, direction)
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result),
                "result_latex": expression_to_latex(result),
                "point": str(point_expr),
                "direction": direction
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def taylor_series(
        self,
        expr_str: str,
        var: str = "x",
        point: str = "0",
        order: int = 6
    ) -> dict:
        """
        Compute Taylor/Maclaurin series expansion.
        """
        try:
            expr, _ = parse_expression(expr_str)
            symbol = get_symbol(var)
            point_expr, _ = parse_expression(point)
            
            result = series(expr, symbol, point_expr, order)
            # Remove the O() term for cleaner display
            result_without_o = result.removeO()
            
            return {
                "success": True,
                "input": str(expr),
                "input_latex": expression_to_latex(expr),
                "result": str(result),
                "result_latex": expression_to_latex(result),
                "result_truncated": str(result_without_o),
                "result_truncated_latex": expression_to_latex(result_without_o),
                "point": str(point_expr),
                "order": order
            }
            
        except Exception as e:
            return {
                "success": False,
                "input": expr_str,
                "input_latex": expr_str,
                "error": str(e)
            }
    
    def _get_alternative_forms(self, expr: Expr) -> list[dict]:
        """Generate alternative representations of an expression."""
        forms = []
        
        try:
            # Expanded form
            expanded = expand(expr)
            if str(expanded) != str(expr):
                forms.append({
                    "form": "expanded",
                    "expression": str(expanded),
                    "latex": expression_to_latex(expanded)
                })
        except:
            pass
        
        try:
            # Factored form
            factored = factor(expr)
            if str(factored) != str(expr):
                forms.append({
                    "form": "factored",
                    "expression": str(factored),
                    "latex": expression_to_latex(factored)
                })
        except:
            pass
        
        try:
            # Trig simplified
            trig = trigsimp(expr)
            if str(trig) != str(expr):
                forms.append({
                    "form": "trig_simplified",
                    "expression": str(trig),
                    "latex": expression_to_latex(trig)
                })
        except:
            pass
        
        return forms


# Singleton instance
cas_engine = CASEngine()
