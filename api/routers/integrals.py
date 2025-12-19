"""
Integration computation endpoints.
"""
from fastapi import APIRouter, HTTPException

from models.schemas import IntegralRequest, DefiniteIntegralRequest, CalculationResponse
from services.cas_engine import cas_engine

router = APIRouter(prefix="/integral", tags=["Integrals"])


@router.post("", response_model=CalculationResponse)
async def compute_integral(request: IntegralRequest):
    """
    Compute the indefinite integral (antiderivative) of an expression.
    
    Supports:
    - Standard notation (x^2, sin(x), e^x)
    - Automatic technique selection
    - Step-by-step solutions
    
    Result includes + C (constant of integration).
    """
    result = cas_engine.integrate_expr(
        expr_str=request.expression,
        var=request.variable,
        show_steps=request.show_steps
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return CalculationResponse(**result)


@router.post("/definite")
async def compute_definite_integral(request: DefiniteIntegralRequest):
    """
    Compute a definite integral over specified bounds.
    
    Bounds can be:
    - Numeric values (0, 1, -5)
    - Symbolic expressions (pi, e, sqrt(2))
    - Infinity (inf, -inf)
    
    Returns both symbolic result and numeric approximation when possible.
    """
    result = cas_engine.definite_integral(
        expr_str=request.expression,
        var=request.variable,
        lower=request.lower_bound,
        upper=request.upper_bound,
        show_steps=request.show_steps
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return result
