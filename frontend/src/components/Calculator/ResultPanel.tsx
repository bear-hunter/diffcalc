'use client';

import { CalculationResult } from '@/lib/api';
import LaTeX from '@/components/ui/LaTeX';

interface ResultPanelProps {
    result: CalculationResult | null;
    error: string | null;
    loading: boolean;
}

export function ResultPanel({ result, error, loading }: ResultPanelProps) {
    if (loading) {
        return (
            <div className="glass-card p-8 animate-pulse-glow">
                <div className="flex items-center justify-center gap-3">
                    <span className="animate-spin w-6 h-6 border-2 border-primary border-t-transparent rounded-full" />
                    <span className="text-foreground-muted">Computing...</span>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="glass-card p-6 border-error/50 animate-fade-in">
                <div className="flex items-start gap-3">
                    <span className="text-error text-xl">⚠</span>
                    <div>
                        <h3 className="text-error font-semibold mb-1">Error</h3>
                        <p className="text-foreground-muted">{error}</p>
                    </div>
                </div>
            </div>
        );
    }

    if (!result) {
        return (
            <div className="glass-card p-8 text-center">
                <p className="text-foreground-muted">
                    Enter an expression and click Calculate to see results
                </p>
            </div>
        );
    }

    return (
        <div className="glass-card p-6 animate-fade-in">
            {/* Input Expression */}
            <div className="mb-6 pb-4 border-b border-glass-border">
                <h3 className="text-sm font-medium text-foreground-muted mb-2">Input</h3>
                <div className="text-xl">
                    <LaTeX math={result.input_latex} display />
                </div>
            </div>

            {/* Result */}
            <div className="mb-6">
                <h3 className="text-sm font-medium text-foreground-muted mb-2">Result</h3>
                <div className="p-4 rounded-lg bg-primary/10 border border-primary/20">
                    <div className="text-2xl text-center">
                        <LaTeX math={result.result_latex || ''} display />
                    </div>
                </div>
            </div>

            {/* Numeric value for definite integrals */}
            {result.numeric_value !== undefined && (
                <div className="mb-6 p-4 rounded-lg bg-success/10 border border-success/20">
                    <span className="text-sm font-medium text-foreground-muted">Numeric value: </span>
                    <span className="font-mono text-lg text-success">
                        ≈ {result.numeric_value.toFixed(8)}
                    </span>
                </div>
            )}

            {/* Alternative Forms */}
            {result.alternative_forms && result.alternative_forms.length > 0 && (
                <div className="mb-6">
                    <h3 className="text-sm font-medium text-foreground-muted mb-2">Alternative Forms</h3>
                    <div className="space-y-2">
                        {result.alternative_forms.map((form, index) => (
                            <div
                                key={index}
                                className="p-3 rounded-lg bg-background-secondary/50 flex items-center justify-between"
                            >
                                <span className="text-sm text-foreground-muted capitalize">{form.form.replace('_', ' ')}</span>
                                <LaTeX math={form.latex} />
                            </div>
                        ))}
                    </div>
                </div>
            )}

            {/* Copy buttons */}
            <div className="flex gap-2 justify-end">
                <button
                    onClick={() => navigator.clipboard.writeText(result.result || '')}
                    className="px-3 py-1.5 text-sm rounded-lg bg-background-secondary hover:bg-primary/20 transition-colors"
                >
                    📋 Copy Text
                </button>
                <button
                    onClick={() => navigator.clipboard.writeText(result.result_latex || '')}
                    className="px-3 py-1.5 text-sm rounded-lg bg-background-secondary hover:bg-primary/20 transition-colors"
                >
                    📝 Copy LaTeX
                </button>
            </div>
        </div>
    );
}

export default ResultPanel;
