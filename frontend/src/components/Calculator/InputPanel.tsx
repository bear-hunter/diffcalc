'use client';

import { useState, useCallback } from 'react';
import { CalculationType } from '@/hooks/useCalculation';

interface InputPanelProps {
    onCalculate: (type: CalculationType, params: Record<string, unknown>) => void;
    loading: boolean;
}

export function InputPanel({ onCalculate, loading }: InputPanelProps) {
    const [expression, setExpression] = useState('');
    const [variable, setVariable] = useState('x');
    const [calculationType, setCalculationType] = useState<CalculationType>('derivative');

    // Derivative specific
    const [order, setOrder] = useState(1);

    // Definite integral specific
    const [lowerBound, setLowerBound] = useState('0');
    const [upperBound, setUpperBound] = useState('1');

    // Limit specific
    const [point, setPoint] = useState('0');
    const [direction, setDirection] = useState<'+-' | '+' | '-'>('+-');

    // Series specific
    const [seriesOrder, setSeriesOrder] = useState(6);

    const handleSubmit = useCallback((e: React.FormEvent) => {
        e.preventDefault();
        if (!expression.trim()) return;

        const params: Record<string, unknown> = {
            expression,
            variable,
        };

        switch (calculationType) {
            case 'derivative':
                params.order = order;
                break;
            case 'definite_integral':
                params.lower_bound = lowerBound;
                params.upper_bound = upperBound;
                break;
            case 'limit':
                params.point = point;
                params.direction = direction;
                break;
            case 'series':
                params.point = point;
                params.order = seriesOrder;
                break;
        }

        onCalculate(calculationType, params);
    }, [expression, variable, calculationType, order, lowerBound, upperBound, point, direction, seriesOrder, onCalculate]);

    const tabs: { type: CalculationType; label: string; icon: string }[] = [
        { type: 'derivative', label: 'Derivative', icon: 'd/dx' },
        { type: 'integral', label: 'Integral', icon: '∫' },
        { type: 'definite_integral', label: 'Definite ∫', icon: '∫ₐᵇ' },
        { type: 'limit', label: 'Limit', icon: 'lim' },
        { type: 'series', label: 'Series', icon: 'Σ' },
    ];

    return (
        <div className="glass-card p-6">
            {/* Tab Navigation */}
            <div className="flex flex-wrap gap-2 mb-6">
                {tabs.map((tab) => (
                    <button
                        key={tab.type}
                        onClick={() => setCalculationType(tab.type)}
                        className={`tab ${calculationType === tab.type ? 'active' : ''}`}
                    >
                        <span className="mr-2 font-mono">{tab.icon}</span>
                        {tab.label}
                    </button>
                ))}
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
                {/* Expression Input */}
                <div>
                    <label className="block text-sm font-medium mb-2 text-foreground-muted">
                        Expression
                    </label>
                    <input
                        type="text"
                        value={expression}
                        onChange={(e) => setExpression(e.target.value)}
                        placeholder="e.g., x^2 * sin(x)"
                        className="input-field text-lg"
                        autoComplete="off"
                    />
                </div>

                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                    {/* Variable */}
                    <div>
                        <label className="block text-sm font-medium mb-2 text-foreground-muted">
                            Variable
                        </label>
                        <input
                            type="text"
                            value={variable}
                            onChange={(e) => setVariable(e.target.value)}
                            className="input-field"
                            maxLength={2}
                        />
                    </div>

                    {/* Derivative-specific: Order */}
                    {calculationType === 'derivative' && (
                        <div>
                            <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                Order
                            </label>
                            <input
                                type="number"
                                value={order}
                                onChange={(e) => setOrder(Math.max(1, parseInt(e.target.value) || 1))}
                                min={1}
                                max={10}
                                className="input-field"
                            />
                        </div>
                    )}

                    {/* Definite integral bounds */}
                    {calculationType === 'definite_integral' && (
                        <>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Lower Bound
                                </label>
                                <input
                                    type="text"
                                    value={lowerBound}
                                    onChange={(e) => setLowerBound(e.target.value)}
                                    placeholder="0"
                                    className="input-field"
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Upper Bound
                                </label>
                                <input
                                    type="text"
                                    value={upperBound}
                                    onChange={(e) => setUpperBound(e.target.value)}
                                    placeholder="1"
                                    className="input-field"
                                />
                            </div>
                        </>
                    )}

                    {/* Limit: point and direction */}
                    {calculationType === 'limit' && (
                        <>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Point
                                </label>
                                <input
                                    type="text"
                                    value={point}
                                    onChange={(e) => setPoint(e.target.value)}
                                    placeholder="0, inf, -inf"
                                    className="input-field"
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Direction
                                </label>
                                <select
                                    value={direction}
                                    onChange={(e) => setDirection(e.target.value as '+-' | '+' | '-')}
                                    className="input-field"
                                >
                                    <option value="+-">Both sides</option>
                                    <option value="+">From right</option>
                                    <option value="-">From left</option>
                                </select>
                            </div>
                        </>
                    )}

                    {/* Series: point and order */}
                    {calculationType === 'series' && (
                        <>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Around Point
                                </label>
                                <input
                                    type="text"
                                    value={point}
                                    onChange={(e) => setPoint(e.target.value)}
                                    placeholder="0 (Maclaurin)"
                                    className="input-field"
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium mb-2 text-foreground-muted">
                                    Terms
                                </label>
                                <input
                                    type="number"
                                    value={seriesOrder}
                                    onChange={(e) => setSeriesOrder(Math.max(1, Math.min(20, parseInt(e.target.value) || 6)))}
                                    min={1}
                                    max={20}
                                    className="input-field"
                                />
                            </div>
                        </>
                    )}
                </div>

                {/* Submit Button */}
                <button
                    type="submit"
                    disabled={loading || !expression.trim()}
                    className="btn-gradient w-full mt-4 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
                >
                    {loading ? (
                        <>
                            <span className="animate-spin inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full" />
                            Computing...
                        </>
                    ) : (
                        <>Calculate</>
                    )}
                </button>
            </form>

            {/* Quick Examples */}
            <div className="mt-6 pt-4 border-t border-glass-border">
                <p className="text-sm text-foreground-muted mb-2">Try these examples:</p>
                <div className="flex flex-wrap gap-2">
                    {[
                        { expr: 'x^2 * sin(x)', label: "x² sin(x)" },
                        { expr: 'e^x * cos(x)', label: "eˣ cos(x)" },
                        { expr: '1/(1+x^2)', label: '1/(1+x²)' },
                        { expr: 'ln(x)', label: 'ln(x)' },
                    ].map((example) => (
                        <button
                            key={example.expr}
                            onClick={() => setExpression(example.expr)}
                            className="px-3 py-1 rounded-full text-sm bg-background-secondary hover:bg-primary/20 transition-colors"
                        >
                            {example.label}
                        </button>
                    ))}
                </div>
            </div>
        </div>
    );
}

export default InputPanel;
