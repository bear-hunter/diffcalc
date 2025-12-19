"""
Derivative & Integration Calculator API

FastAPI backend providing symbolic mathematics through SymPy.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import derivatives_router, integrals_router, analysis_router

app = FastAPI(
    title="Calculus Calculator API",
    description="""
A powerful symbolic mathematics API for computing derivatives, integrals, limits, and more.

## Features

- **Derivatives**: Symbolic, nth-order, and partial derivatives with step-by-step solutions
- **Integrals**: Indefinite and definite integration with multiple techniques
- **Analysis**: Limits, Taylor/Maclaurin series, simplification
- **LaTeX Output**: All results include LaTeX representation for professional display

## Input Format

Mathematical expressions can use:
- Standard operators: `+`, `-`, `*`, `/`, `^` (or `**`)
- Functions: `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, etc.
- Constants: `pi`, `e`, `i`
- Multiple variables: `x`, `y`, `z`, etc.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS configuration for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(derivatives_router, prefix="/api")
app.include_router(integrals_router, prefix="/api")
app.include_router(analysis_router, prefix="/api")


@app.get("/")
async def root():
    """Health check and API info."""
    return {
        "name": "Calculus Calculator API",
        "version": "1.0.0",
        "status": "healthy",
        "docs": "/docs"
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
