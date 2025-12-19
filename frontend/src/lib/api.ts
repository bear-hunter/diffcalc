/**
 * API client for the calculus calculator backend
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface SolutionStep {
  rule: string;
  expression: string;
  expression_latex: string;
}

export interface CalculationResult {
  success: boolean;
  input: string;
  input_latex: string;
  result?: string;
  result_latex?: string;
  steps: SolutionStep[];
  error?: string;
  alternative_forms?: Array<{
    form: string;
    expression: string;
    latex: string;
  }>;
  numeric_value?: number;
  bounds?: {
    lower: string;
    upper: string;
  };
}

export interface ParseResult {
  valid: boolean;
  parsed?: string;
  latex?: string;
  variables: string[];
  error?: string;
}

interface DerivativeParams {
  expression: string;
  variable?: string;
  order?: number;
  show_steps?: boolean;
}

interface PartialDerivativeParams {
  expression: string;
  variables: string[];
  show_steps?: boolean;
}

interface IntegralParams {
  expression: string;
  variable?: string;
  show_steps?: boolean;
}

interface DefiniteIntegralParams extends IntegralParams {
  lower_bound: string;
  upper_bound: string;
}

interface LimitParams {
  expression: string;
  variable?: string;
  point: string;
  direction?: '+-' | '+' | '-';
}

interface SeriesParams {
  expression: string;
  variable?: string;
  point?: string;
  order?: number;
}

async function apiRequest<T>(endpoint: string, body: unknown): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `API Error: ${response.status}`);
  }

  return response.json();
}

export const api = {
  // Derivatives
  async derivative(params: DerivativeParams): Promise<CalculationResult> {
    return apiRequest('/api/derivative', {
      expression: params.expression,
      variable: params.variable || 'x',
      order: params.order || 1,
      show_steps: params.show_steps ?? true,
    });
  },

  async partialDerivative(params: PartialDerivativeParams): Promise<CalculationResult> {
    return apiRequest('/api/derivative/partial', {
      expression: params.expression,
      variables: params.variables,
      show_steps: params.show_steps ?? true,
    });
  },

  // Integrals
  async integral(params: IntegralParams): Promise<CalculationResult> {
    return apiRequest('/api/integral', {
      expression: params.expression,
      variable: params.variable || 'x',
      show_steps: params.show_steps ?? true,
    });
  },

  async definiteIntegral(params: DefiniteIntegralParams): Promise<CalculationResult> {
    return apiRequest('/api/integral/definite', {
      expression: params.expression,
      variable: params.variable || 'x',
      lower_bound: params.lower_bound,
      upper_bound: params.upper_bound,
      show_steps: params.show_steps ?? true,
    });
  },

  // Analysis
  async limit(params: LimitParams): Promise<CalculationResult> {
    return apiRequest('/api/analysis/limit', {
      expression: params.expression,
      variable: params.variable || 'x',
      point: params.point,
      direction: params.direction || '+-',
    });
  },

  async series(params: SeriesParams): Promise<CalculationResult> {
    return apiRequest('/api/analysis/series', {
      expression: params.expression,
      variable: params.variable || 'x',
      point: params.point || '0',
      order: params.order || 6,
    });
  },

  async simplify(expression: string, method: string = 'simplify'): Promise<CalculationResult> {
    return apiRequest('/api/analysis/simplify', {
      expression,
      method,
    });
  },

  async parse(expression: string): Promise<ParseResult> {
    return apiRequest('/api/analysis/parse', { expression });
  },

  // Health check
  async health(): Promise<{ status: string }> {
    const response = await fetch(`${API_BASE_URL}/api/health`);
    return response.json();
  },
};

export default api;
