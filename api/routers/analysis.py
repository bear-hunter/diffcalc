"""
Analysis endpoints: limits, series, simplification.
"""
from typing import Literal
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from models.schemas import SimplifyRequest, ParseRequest, ParseResponse
from services.cas_engine import cas_engine
from services.parser import validate_expression

router = APIRouter(prefix="/analysis", tags=["Analysis"])


class LimitRequest(BaseModel):
    """Request model for limit computation."""
    expression: str
    variable: str = "x"
    point: str = "0"
    direction: Literal["+-", "+", "-"] = "+-"


class SeriesRequest(BaseModel):
    """Request model for Taylor series expansion."""
    expression: str
    variable: str = "x"
    point: str = "0"
    order: int = Field(default=6, ge=1, le=20)


@router.post("/limit")
async def compute_limit(request: LimitRequest):
    """
    Compute the limit of an expression as variable approaches a point.
    
    Direction options:
    - "+-": Both sides (default)
    - "+": Right-hand limit (from above)
    - "-": Left-hand limit (from below)
    
    Point can be "inf" or "-inf" for limits at infinity.
    """
    result = cas_engine.compute_limit(
        expr_str=request.expression,
        var=request.variable,
        point=request.point,
        direction=request.direction
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return result


@router.post("/series")
async def compute_series(request: SeriesRequest):
    """
    Compute Taylor/Maclaurin series expansion.
    
    Maclaurin series: when point = 0
    Taylor series: for any other point
    
    Order controls the number of terms.
    """
    result = cas_engine.taylor_series(
        expr_str=request.expression,
        var=request.variable,
        point=request.point,
        order=request.order
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return result


@router.post("/simplify")
async def simplify_expression(request: SimplifyRequest):
    """
    Simplify an expression using various methods.
    
    Methods:
    - simplify: General simplification
    - expand: Expand products and powers
    - factor: Factor the expression
    - trigsimp: Simplify trigonometric expressions
    - collect: Collect like terms
    """
    result = cas_engine.simplify_expr(
        expr_str=request.expression,
        method=request.method
    )
    
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("error", "Computation failed"))
    
    return result


@router.post("/parse", response_model=ParseResponse)
async def parse_expression_endpoint(request: ParseRequest):
    """
    Validate and parse a mathematical expression.
    
    Returns:
    - Whether the expression is valid
    - Parsed canonical form
    - LaTeX representation
    - List of variables found
    """
    is_valid, parsed, latex_str, variables = validate_expression(request.expression)
    
    if is_valid:
        return ParseResponse(
            valid=True,
            parsed=parsed,
            latex=latex_str,
            variables=variables
        )
    else:
        return ParseResponse(
            valid=False,
            error="Invalid expression syntax"
        )
