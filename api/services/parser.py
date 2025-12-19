"""
Expression parser for converting string input to SymPy expressions.
"""
import re
from typing import Optional
from sympy import (
    sympify, symbols, Symbol, latex,
    sin, cos, tan, cot, sec, csc,
    asin, acos, atan, acot, asec, acsc,
    sinh, cosh, tanh, coth, sech, csch,
    exp, log, ln, sqrt, Abs,
    pi, E, I, oo
)
from sympy.parsing.sympy_parser import (
    parse_expr, 
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


# Standard transformations for parsing
TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,  # Allows ^ for exponentiation
)

# Common function aliases
FUNCTION_ALIASES = {
    'arcsin': 'asin',
    'arccos': 'acos',
    'arctan': 'atan',
    'arccot': 'acot',
    'arcsec': 'asec',
    'arccsc': 'acsc',
    'ln': 'log',  # ln is log in SymPy
}


def preprocess_expression(expr_str: str) -> str:
    """
    Preprocess the expression string for SymPy parsing.
    - Replace ^ with ** for exponentiation
    - Handle common function aliases
    - Handle implied multiplication
    """
    result = expr_str.strip()
    
    # Replace ^ with ** (handled by convert_xor, but just to be safe)
    result = result.replace('^', '**')
    
    # Apply function aliases
    for alias, func in FUNCTION_ALIASES.items():
        result = re.sub(rf'\b{alias}\b', func, result, flags=re.IGNORECASE)
    
    return result


def parse_expression(expr_str: str, local_vars: Optional[dict] = None):
    """
    Parse a mathematical expression string into a SymPy expression.
    
    Args:
        expr_str: The expression string to parse
        local_vars: Optional dictionary of local variables/symbols
        
    Returns:
        Tuple of (expression, list of free symbols found)
        
    Raises:
        ValueError: If the expression cannot be parsed
    """
    if not expr_str or not expr_str.strip():
        raise ValueError("Expression cannot be empty")
    
    preprocessed = preprocess_expression(expr_str)
    
    # Default local dictionary with common symbols and functions
    local_dict = {
        'e': E,
        'pi': pi,
        'i': I,
        'inf': oo,
        'infinity': oo,
        # Trig functions
        'sin': sin, 'cos': cos, 'tan': tan,
        'cot': cot, 'sec': sec, 'csc': csc,
        # Inverse trig
        'asin': asin, 'acos': acos, 'atan': atan,
        'acot': acot, 'asec': asec, 'acsc': acsc,
        # Hyperbolic
        'sinh': sinh, 'cosh': cosh, 'tanh': tanh,
        'coth': coth, 'sech': sech, 'csch': csch,
        # Others
        'exp': exp, 'log': log, 'ln': log,
        'sqrt': sqrt, 'abs': Abs,
    }
    
    if local_vars:
        local_dict.update(local_vars)
    
    try:
        expr = parse_expr(
            preprocessed, 
            local_dict=local_dict,
            transformations=TRANSFORMATIONS,
            evaluate=True
        )
        
        # Get free symbols (variables) from the expression
        free_vars = sorted([str(s) for s in expr.free_symbols])
        
        return expr, free_vars
        
    except Exception as e:
        raise ValueError(f"Failed to parse expression: {str(e)}")


def expression_to_latex(expr) -> str:
    """Convert a SymPy expression to LaTeX string."""
    try:
        return latex(expr)
    except Exception:
        return str(expr)


def validate_expression(expr_str: str) -> tuple[bool, Optional[str], Optional[str], list[str]]:
    """
    Validate an expression and return parsing results.
    
    Returns:
        Tuple of (is_valid, parsed_str, latex_str, list of variables)
    """
    try:
        expr, variables = parse_expression(expr_str)
        return True, str(expr), expression_to_latex(expr), variables
    except ValueError as e:
        return False, None, None, []


def get_symbol(var_name: str) -> Symbol:
    """Get or create a SymPy symbol for a variable name."""
    return Symbol(var_name, real=True)
