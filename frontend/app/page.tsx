"use client";

import { useState } from "react";
import { ThemeToggle } from "@/components/theme-toggle";
import { InputForm } from "@/components/input-form";
import { Dashboard } from "@/components/dashboard";
import { FullAnalysisResponse } from "@/types";
import { Loader2 } from "lucide-react";

export default function Home() {
  const [analysis, setAnalysis] = useState<FullAnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-primary">SIH26092</h1>
            <p className="text-sm text-muted-foreground">
              Architecture-Driven Decision Support Platform
            </p>
          </div>
          <ThemeToggle />
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {loading && (
          <div className="flex justify-center items-center py-12">
            <Loader2 className="h-8 w-8 animate-spin text-primary" />
            <span className="ml-3 text-lg">Analyzing your business opportunity...</span>
          </div>
        )}

        {!analysis && !loading && (
          <InputForm onSubmit={setAnalysis} onLoadingChange={setLoading} />
        )}

        {analysis && !loading && (
          <Dashboard analysis={analysis} onReset={() => setAnalysis(null)} />
        )}
      </main>

      {/* Footer */}
      <footer className="border-t mt-12">
        <div className="container mx-auto px-4 py-6 text-center text-sm text-muted-foreground">
          <p>© 2026 SIH26092 Platform. Powered by FastAPI and Next.js 15.</p>
        </div>
      </footer>
    </div>
  );
}
