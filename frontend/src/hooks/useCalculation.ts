'use client';

import { useState, useCallback } from 'react';
import { api, CalculationResult } from '@/lib/api';

export type CalculationType = 'derivative' | 'integral' | 'definite_integral' | 'limit' | 'series';

interface CalculationState {
    result: CalculationResult | null;
    loading: boolean;
    error: string | null;
}

interface UseCalculationReturn extends CalculationState {
    calculate: (type: CalculationType, params: Record<string, unknown>) => Promise<void>;
    clear: () => void;
}

export function useCalculation(): UseCalculationReturn {
    const [state, setState] = useState<CalculationState>({
        result: null,
        loading: false,
        error: null,
    });

    const calculate = useCallback(async (type: CalculationType, params: Record<string, unknown>) => {
        setState({ result: null, loading: true, error: null });

        try {
            let result: CalculationResult;

            switch (type) {
                case 'derivative':
                    result = await api.derivative({
                        expression: params.expression as string,
                        variable: params.variable as string,
                        order: params.order as number,
                        show_steps: true,
                    });
                    break;

                case 'integral':
                    result = await api.integral({
                        expression: params.expression as string,
                        variable: params.variable as string,
                        show_steps: true,
                    });
                    break;

                case 'definite_integral':
                    result = await api.definiteIntegral({
                        expression: params.expression as string,
                        variable: params.variable as string,
                        lower_bound: params.lower_bound as string,
                        upper_bound: params.upper_bound as string,
                        show_steps: true,
                    });
                    break;

                case 'limit':
                    result = await api.limit({
                        expression: params.expression as string,
                        variable: params.variable as string,
                        point: params.point as string,
                        direction: params.direction as '+-' | '+' | '-',
                    });
                    break;

                case 'series':
                    result = await api.series({
                        expression: params.expression as string,
                        variable: params.variable as string,
                        point: params.point as string,
                        order: params.order as number,
                    });
                    break;

                default:
                    throw new Error(`Unknown calculation type: ${type}`);
            }

            setState({ result, loading: false, error: null });
        } catch (err) {
            setState({
                result: null,
                loading: false,
                error: err instanceof Error ? err.message : 'An error occurred',
            });
        }
    }, []);

    const clear = useCallback(() => {
        setState({ result: null, loading: false, error: null });
    }, []);

    return {
        ...state,
        calculate,
        clear,
    };
}

export default useCalculation;
