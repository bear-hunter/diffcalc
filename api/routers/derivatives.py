"""
Derivative computation endpoints.
"""
from fastapi import APIRouter, HTTPException

from models.schemas import DerivativeRequest, PartialDerivativeRequest, CalculationResponse
from services.cas_engine import cas_engine

router = APIRouter(prefix="/derivative", tags=["Derivatives"])


@router.post("", response_model=CalculationResponse)
async def compute_derivative(request: DerivativeRequest):
    """
    Compute the derivative of an expression.
    
    Supports:
    - Standard notation (x^2, sin(x), e^x)
    - Higher-order derivatives via `order` parameter
    - Step-by-step solutions
    """
    result = cas_engine.differentiate(
        expr_str=request.expression,
        var=request.variable,
        order=request.order,
        show_steps=request.show_steps
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return CalculationResponse(**result)


@router.post("/nth", response_model=CalculationResponse)
async def compute_nth_derivative(request: DerivativeRequest):
    """
    Compute the nth derivative of an expression.
    Alias for the main endpoint with explicit order parameter.
    """
    return await compute_derivative(request)


@router.post("/partial", response_model=CalculationResponse)
async def compute_partial_derivative(request: PartialDerivativeRequest):
    """
    Compute partial derivatives with respect to multiple variables.
    
    Example: For f(x,y) = x^2*y^3, differentiate first with respect to x, then y:
    variables: ["x", "y"] gives ∂²f/∂y∂x = 6xy²
    """
    result = cas_engine.partial_derivative(
        expr_str=request.expression,
        variables=request.variables,
        show_steps=request.show_steps
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return CalculationResponse(**result)
