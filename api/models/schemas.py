"""
Pydantic models for API request/response schemas.
"""
from typing import Optional, Literal
from pydantic import BaseModel, Field


class ExpressionRequest(BaseModel):
    """Base request model for mathematical expressions."""
    expression: str = Field(..., description="Mathematical expression in standard notation")
    variable: str = Field(default="x", description="Variable to differentiate/integrate with respect to")
    

class DerivativeRequest(ExpressionRequest):
    """Request model for derivative computation."""
    order: int = Field(default=1, ge=1, description="Order of derivative")
    show_steps: bool = Field(default=True, description="Whether to show step-by-step solution")


class PartialDerivativeRequest(ExpressionRequest):
    """Request model for partial derivative computation."""
    variables: list[str] = Field(..., description="Variables to differentiate with respect to, in order")
    show_steps: bool = Field(default=True, description="Whether to show step-by-step solution")


class IntegralRequest(ExpressionRequest):
    """Request model for integration."""
    show_steps: bool = Field(default=True, description="Whether to show step-by-step solution")


class DefiniteIntegralRequest(IntegralRequest):
    """Request model for definite integration."""
    lower_bound: str = Field(..., description="Lower bound of integration")
    upper_bound: str = Field(..., description="Upper bound of integration")


class SolutionStep(BaseModel):
    """A single step in a solution."""
    rule: str = Field(..., description="Name of the rule applied")
    expression: str = Field(..., description="Expression after applying the rule")
    expression_latex: str = Field(..., description="LaTeX representation")


class CalculationResponse(BaseModel):
    """Standard response model for calculations."""
    success: bool
    input: str
    input_latex: str
    result: Optional[str] = None
    result_latex: Optional[str] = None
    steps: list[SolutionStep] = Field(default_factory=list)
    error: Optional[str] = None
    alternative_forms: list[dict] = Field(default_factory=list)


class SimplifyRequest(BaseModel):
    """Request model for expression simplification."""
    expression: str
    method: Literal["simplify", "expand", "factor", "trigsimp", "collect"] = "simplify"


class ParseRequest(BaseModel):
    """Request model for expression parsing/validation."""
    expression: str


class ParseResponse(BaseModel):
    """Response model for expression parsing."""
    valid: bool
    parsed: Optional[str] = None
    latex: Optional[str] = None
    variables: list[str] = Field(default_factory=list)
    error: Optional[str] = None
