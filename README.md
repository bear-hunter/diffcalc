# 🧮 Calculus Calculator

A full-stack symbolic mathematics calculator featuring **derivatives**, **integrals**, **limits**, and **Taylor series** with step-by-step solutions.

> **Tech Stack Experiment**: This project explores using **Python (FastAPI)** as the backend and **Next.js** as the frontend framework with **Bun** as the package manager.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-16-black?logo=next.js&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![Bun](https://img.shields.io/badge/Bun-Package%20Manager-FBF0DF?logo=bun&logoColor=black)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-4-38B2AC?logo=tailwindcss&logoColor=white)

---

## ✨ Features

### Mathematical Operations

- **Derivatives** – Standard, nth-order, and partial derivatives
- **Integrals** – Indefinite and definite integration with bounds
- **Limits** – Left, right, and two-sided limits (including at infinity)
- **Series** – Taylor and Maclaurin series expansions

### User Experience

- 📝 Step-by-step solutions with rule explanations
- 🎨 Beautiful LaTeX rendering via KaTeX
- 🔄 Alternative forms (expanded, factored, simplified)
- 🌙 Modern glassmorphism UI design

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                            │
│                    Next.js 16 + React 19                    │
│                    (Bun Package Manager)                    │
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │ InputPanel  │  │ ResultPanel │  │     StepsPanel      │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│           │              ▲                   ▲              │
│           └──────────────┴───────────────────┘              │
│                          │                                  │
│                   useCalculation Hook                       │
│                          │                                  │
│                      API Client                             │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP/JSON
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                         Backend                             │
│                   FastAPI + Python 3.10+                    │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                      Routers                         │   │
│  │  /api/derivative  /api/integral  /api/analysis       │   │
│  └──────────────────────────────────────────────────────┘   │
│                          │                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                    CAS Engine                        │   │
│  │               (SymPy + Step Generator)               │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **Bun** (or npm/yarn/pnpm)

### Installation

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd derivative-integration-calculator
```

#### 2. Set Up the Backend (Python/FastAPI)

```bash
cd api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Set Up the Frontend (Next.js/Bun)

```bash
cd frontend

# Install dependencies with Bun
bun install
```

### Running the Application

#### Start the Backend Server

```bash
cd api
source venv/bin/activate  # If not already activated
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### Start the Frontend Development Server

```bash
cd frontend
bun dev
```

The frontend will be available at http://localhost:3000

---

## 📡 API Endpoints

### Derivatives

| Endpoint                  | Method | Description                |
| ------------------------- | ------ | -------------------------- |
| `/api/derivative`         | POST   | Compute derivative         |
| `/api/derivative/nth`     | POST   | Compute nth derivative     |
| `/api/derivative/partial` | POST   | Compute partial derivative |

### Integrals

| Endpoint                 | Method | Description                 |
| ------------------------ | ------ | --------------------------- |
| `/api/integral`          | POST   | Compute indefinite integral |
| `/api/integral/definite` | POST   | Compute definite integral   |

### Analysis

| Endpoint                 | Method | Description                     |
| ------------------------ | ------ | ------------------------------- |
| `/api/analysis/limit`    | POST   | Compute limit                   |
| `/api/analysis/series`   | POST   | Compute Taylor/Maclaurin series |
| `/api/analysis/simplify` | POST   | Simplify expression             |
| `/api/analysis/parse`    | POST   | Parse and validate expression   |

### Example Request

```bash
curl -X POST "http://localhost:8000/api/derivative" \
  -H "Content-Type: application/json" \
  -d '{"expression": "x^3 + sin(x)", "variable": "x", "order": 1, "show_steps": true}'
```

### Example Response

```json
{
  "success": true,
  "input": "x**3 + sin(x)",
  "input_latex": "x^{3} + \\sin{\\left(x \\right)}",
  "result": "3*x**2 + cos(x)",
  "result_latex": "3 x^{2} + \\cos{\\left(x \\right)}",
  "steps": [
    {
      "rule": "Sum Rule",
      "expression": "d/dx(x^3) + d/dx(sin(x))",
      "expression_latex": "\\frac{d}{dx}x^{3} + \\frac{d}{dx}\\sin(x)"
    },
    {
      "rule": "Power Rule",
      "expression": "3*x^2 + d/dx(sin(x))",
      "expression_latex": "3x^{2} + \\frac{d}{dx}\\sin(x)"
    },
    {
      "rule": "Trigonometric Derivative",
      "expression": "3*x^2 + cos(x)",
      "expression_latex": "3x^{2} + \\cos(x)"
    }
  ],
  "alternative_forms": []
}
```

---

## 🧪 Input Format

Mathematical expressions support:

| Feature                | Syntax                                          | Example                  |
| ---------------------- | ----------------------------------------------- | ------------------------ |
| **Operators**          | `+`, `-`, `*`, `/`, `^` or `**`                 | `x^2 + 3*x`              |
| **Functions**          | `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, `ln` | `sin(x) + exp(x)`        |
| **Constants**          | `pi`, `e`, `i`                                  | `2*pi*x`                 |
| **Multiple Variables** | `x`, `y`, `z`, etc.                             | `x^2*y^3`                |
| **Infinity**           | `inf`, `-inf`                                   | Used in limits/integrals |

---

## 🗂️ Project Structure

```
derivative-integration-calculator/
├── api/                          # Python Backend
│   ├── main.py                   # FastAPI app entry point
│   ├── requirements.txt          # Python dependencies
│   ├── models/
│   │   └── schemas.py            # Pydantic request/response models
│   ├── routers/
│   │   ├── derivatives.py        # Derivative endpoints
│   │   ├── integrals.py          # Integral endpoints
│   │   └── analysis.py           # Limit, series, simplify endpoints
│   ├── services/
│   │   ├── cas_engine.py         # Core CAS engine (SymPy wrapper)
│   │   ├── parser.py             # Expression parsing utilities
│   │   └── steps.py              # Step-by-step solution generator
│   └── tests/                    # Backend tests
│
└── frontend/                     # Next.js Frontend
    ├── package.json              # Dependencies (managed by Bun)
    ├── next.config.ts            # Next.js configuration
    ├── tsconfig.json             # TypeScript configuration
    ├── tailwind.config.ts        # Tailwind CSS configuration
    └── src/
        ├── app/
        │   ├── layout.tsx        # Root layout
        │   ├── page.tsx          # Home page
        │   └── globals.css       # Global styles
        ├── components/
        │   ├── Calculator/       # Calculator components
        │   │   ├── InputPanel.tsx
        │   │   ├── ResultPanel.tsx
        │   │   └── StepsPanel.tsx
        │   └── ui/
        │       └── LaTeX.tsx     # KaTeX LaTeX renderer
        ├── hooks/
        │   └── useCalculation.ts # Calculation state management
        └── lib/
            └── api.ts            # API client
```

---

## 🛠️ Tech Stack Details

### Backend

| Technology   | Purpose                           |
| ------------ | --------------------------------- |
| **FastAPI**  | Modern async Python web framework |
| **SymPy**    | Symbolic mathematics library      |
| **Pydantic** | Data validation and serialization |
| **Uvicorn**  | ASGI server                       |

### Frontend

| Technology        | Purpose                                   |
| ----------------- | ----------------------------------------- |
| **Next.js 16**    | React framework with App Router           |
| **React 19**      | UI library with latest features           |
| **Bun**           | Fast JavaScript runtime & package manager |
| **TailwindCSS 4** | Utility-first CSS framework               |
| **KaTeX**         | Fast LaTeX math rendering                 |
| **TypeScript**    | Type-safe JavaScript                      |

---

## 🔧 Configuration

### Environment Variables

Create a `.env.local` file in the `frontend` directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### CORS Configuration

The backend is configured to accept requests from:

- `http://localhost:3000`
- `http://127.0.0.1:3000`

Modify `api/main.py` to add additional origins for production.

---

## 📝 Scripts

### Backend

```bash
# Run development server
uvicorn main:app --reload

# Run with specific host/port
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend (using Bun)

```bash
# Development
bun dev

# Build for production
bun run build

# Start production server
bun start

# Lint code
bun lint
```

---

## 🎯 Why This Stack?

This project serves as an experiment to evaluate:

1. **Python + FastAPI** as a backend for compute-heavy mathematical operations

   - SymPy provides powerful symbolic math capabilities
   - FastAPI offers excellent async performance and auto-generated docs

2. **Next.js 16 with React 19** for the frontend

   - Server components and App Router for modern patterns
   - React Compiler (babel-plugin-react-compiler) for automatic optimizations

3. **Bun as the package manager**
   - Significantly faster than npm/yarn for installs
   - Native TypeScript support
   - Compatible with the npm ecosystem

---

## 📄 License

MIT License - feel free to use this project for learning and experimentation.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

<p align="center">
  <strong>Powered by SymPy • Built with Next.js & FastAPI</strong>
</p>
