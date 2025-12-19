'use client';

import { InputPanel, ResultPanel, StepsPanel } from '@/components/Calculator';
import { useCalculation } from '@/hooks/useCalculation';

export default function Home() {
  const { result, loading, error, calculate } = useCalculation();

  return (
    <div className="min-h-screen py-8 px-4">
      {/* Header */}
      <header className="max-w-4xl mx-auto text-center mb-8">
        <h1 className="text-4xl md:text-5xl font-bold mb-4 bg-gradient-to-r from-primary via-accent to-secondary bg-clip-text text-transparent">
          Calculus Calculator
        </h1>
        <p className="text-foreground-muted text-lg">
          Compute derivatives, integrals, limits, and series with step-by-step solutions
        </p>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto space-y-6">
        {/* Input Panel */}
        <InputPanel onCalculate={calculate} loading={loading} />

        {/* Results Panel */}
        <ResultPanel result={result} error={error} loading={loading} />

        {/* Steps Panel */}
        {result?.steps && result.steps.length > 0 && (
          <StepsPanel steps={result.steps} />
        )}
      </main>

      {/* Footer */}
      <footer className="max-w-4xl mx-auto mt-12 pt-6 border-t border-glass-border text-center">
        <p className="text-foreground-muted text-sm">
          Powered by SymPy • Built with Next.js & FastAPI
        </p>
        <div className="mt-4 flex justify-center gap-4 text-sm">
          <a
            href="/docs"
            className="text-primary hover:text-primary-hover transition-colors"
          >
            API Docs
          </a>
          <span className="text-foreground-muted">•</span>
          <a
            href="https://github.com"
            target="_blank"
            rel="noopener noreferrer"
            className="text-primary hover:text-primary-hover transition-colors"
          >
            GitHub
          </a>
        </div>
      </footer>
    </div>
  );
}
