"use client";

import { FullAnalysisResponse } from "@/types";
import { FinancialPanel } from "./dashboard/financial-panel";
import { GeoPanel } from "./dashboard/geo-panel";
import { SchemePanel } from "./dashboard/scheme-panel";
import { RecommendationPanel } from "./dashboard/recommendation-panel";
import { UserSummary } from "./dashboard/user-summary";
import { RefreshCw } from "lucide-react";

interface DashboardProps {
  analysis: FullAnalysisResponse;
  onReset: () => void;
}

export function Dashboard({ analysis, onReset }: DashboardProps) {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <h2 className="text-3xl font-bold">Analysis Results</h2>
        <button
          onClick={onReset}
          className="flex items-center gap-2 px-4 py-2 bg-primary text-primary-foreground rounded-md hover:bg-primary/90 transition-colors"
        >
          <RefreshCw className="h-4 w-4" />
          New Analysis
        </button>
      </div>

      {/* User Summary */}
      <UserSummary input={analysis.normalized_input} />

      {/* Main Dashboard Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Financial Analysis */}
        <div className="lg:col-span-2">
          <FinancialPanel financial={analysis.financial_analysis} />
        </div>

        {/* Geospatial Analysis */}
        <div className="lg:col-span-2">
          <GeoPanel geo={analysis.geo_analysis} />
        </div>

        {/* Scheme Analysis */}
        <div className="lg:col-span-2">
          <SchemePanel schemes={analysis.scheme_analysis} />
        </div>

        {/* Recommendation */}
        <div className="lg:col-span-2">
          <RecommendationPanel
            recommendation={analysis.recommendation}
            financial={analysis.financial_analysis}
            geo={analysis.geo_analysis}
            schemes={analysis.scheme_analysis}
          />
        </div>
      </div>
    </div>
  );
}
