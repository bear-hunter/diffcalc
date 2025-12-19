'use client';

import { useState } from 'react';
import { SolutionStep } from '@/lib/api';
import LaTeX from '@/components/ui/LaTeX';

interface StepsPanelProps {
    steps: SolutionStep[];
}

export function StepsPanel({ steps }: StepsPanelProps) {
    const [expanded, setExpanded] = useState(true);

    if (!steps || steps.length === 0) {
        return null;
    }

    return (
        <div className="glass-card p-6 animate-fade-in">
            <button
                onClick={() => setExpanded(!expanded)}
                className="w-full flex items-center justify-between text-left mb-4"
            >
                <h3 className="font-semibold text-lg flex items-center gap-2">
                    <span className="text-primary">📚</span>
                    Step-by-Step Solution
                </h3>
                <span className={`text-foreground-muted transition-transform ${expanded ? 'rotate-180' : ''}`}>
                    ▼
                </span>
            </button>

            {expanded && (
                <div className="space-y-4">
                    {steps.map((step, index) => (
                        <div
                            key={index}
                            className="step-item py-3 animate-fade-in"
                            style={{ animationDelay: `${index * 100}ms` }}
                        >
                            <div className="flex items-start gap-3">
                                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-primary/20 text-primary text-sm flex items-center justify-center font-medium">
                                    {index + 1}
                                </span>
                                <div className="flex-1 min-w-0">
                                    <p className="text-sm font-medium text-primary mb-2">
                                        {step.rule}
                                    </p>
                                    <div className="p-3 rounded-lg bg-background-secondary/50 overflow-x-auto">
                                        <LaTeX math={step.expression_latex} display />
                                    </div>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}

export default StepsPanel;
