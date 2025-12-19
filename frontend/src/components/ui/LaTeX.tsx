'use client';

import { useEffect, useRef } from 'react';
import katex from 'katex';

interface LaTeXProps {
    math: string;
    display?: boolean;
    className?: string;
}

export function LaTeX({ math, display = false, className = '' }: LaTeXProps) {
    const containerRef = useRef<HTMLSpanElement>(null);

    useEffect(() => {
        if (containerRef.current) {
            try {
                katex.render(math, containerRef.current, {
                    displayMode: display,
                    throwOnError: false,
                    errorColor: '#ef4444',
                    trust: true,
                });
            } catch (err) {
                console.error('LaTeX render error:', err);
                if (containerRef.current) {
                    containerRef.current.textContent = math;
                }
            }
        }
    }, [math, display]);

    return (
        <span
            ref={containerRef}
            className={`latex-container ${className}`}
        />
    );
}

export default LaTeX;
