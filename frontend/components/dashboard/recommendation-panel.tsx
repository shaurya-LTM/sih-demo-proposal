"use client";

import { Recommendation, FinancialMetrics, GeoAnalysis, SchemeAnalysis } from "@/types";
import { getRecommendationColor, getScoreBadgeColor } from "@/lib/utils";
import { Target, TrendingUp, AlertTriangle, CheckCircle, ArrowRight } from "lucide-react";
import {
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  ResponsiveContainer,
} from "recharts";

interface RecommendationPanelProps {
  recommendation: Recommendation;
  financial: FinancialMetrics;
  geo: GeoAnalysis;
  schemes: SchemeAnalysis;
}

export function RecommendationPanel({
  recommendation,
  financial,
  geo,
  schemes,
}: RecommendationPanelProps) {
  // Prepare radar chart data
  const radarData = [
    {
      dimension: "Financial",
      score: financial.financial_score,
      fullMark: 100,
    },
    {
      dimension: "Location",
      score: geo.geo_score,
      fullMark: 100,
    },
    {
      dimension: "Schemes",
      score: schemes.scheme_score,
      fullMark: 100,
    },
  ];

  return (
    <div className="bg-card rounded-lg border p-6 shadow-sm">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-xl font-semibold flex items-center gap-2">
          <Target className="h-5 w-5 text-primary" />
          Final Recommendation
        </h3>
        <span className={`px-3 py-1 rounded-full text-sm font-medium ${getScoreBadgeColor(recommendation.overall_score)}`}>
          Overall: {recommendation.overall_score}/100
        </span>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Left: Scores & Category */}
        <div className="space-y-6">
          {/* Category Badge */}
          <div className="bg-background p-6 rounded-lg border text-center">
            <p className="text-sm text-muted-foreground mb-2">Recommendation</p>
            <p className={`text-3xl font-bold ${getRecommendationColor(recommendation.category)}`}>
              {recommendation.category}
            </p>
            <p className="text-sm text-muted-foreground mt-2">
              Confidence: {recommendation.confidence_score.toFixed(1)}%
            </p>
          </div>

          {/* Dimension Scores */}
          <div className="space-y-3">
            <div className="bg-background p-4 rounded-lg border">
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Financial Viability</span>
                <span className="text-sm font-bold">{financial.financial_score}/100</span>
              </div>
              <div className="w-full bg-muted rounded-full h-2">
                <div
                  className="bg-green-600 h-2 rounded-full"
                  style={{ width: `${financial.financial_score}%` }}
                />
              </div>
              <p className="text-xs text-muted-foreground mt-1">
                Weight: {(recommendation.financial_weight * 100).toFixed(0)}%
              </p>
            </div>

            <div className="bg-background p-4 rounded-lg border">
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Location Accessibility</span>
                <span className="text-sm font-bold">{geo.geo_score}/100</span>
              </div>
              <div className="w-full bg-muted rounded-full h-2">
                <div
                  className="bg-blue-600 h-2 rounded-full"
                  style={{ width: `${geo.geo_score}%` }}
                />
              </div>
              <p className="text-xs text-muted-foreground mt-1">
                Weight: {(recommendation.geo_weight * 100).toFixed(0)}%
              </p>
            </div>

            <div className="bg-background p-4 rounded-lg border">
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Scheme Support</span>
                <span className="text-sm font-bold">{schemes.scheme_score}/100</span>
              </div>
              <div className="w-full bg-muted rounded-full h-2">
                <div
                  className="bg-purple-600 h-2 rounded-full"
                  style={{ width: `${schemes.scheme_score}%` }}
                />
              </div>
              <p className="text-xs text-muted-foreground mt-1">
                Weight: {(recommendation.scheme_weight * 100).toFixed(0)}%
              </p>
            </div>
          </div>

          {/* Radar Chart */}
          <div className="bg-background p-4 rounded-lg border">
            <h4 className="text-sm font-semibold mb-2">Score Distribution</h4>
            <ResponsiveContainer width="100%" height={200}>
              <RadarChart data={radarData}>
                <PolarGrid />
                <PolarAngleAxis dataKey="dimension" className="text-xs" />
                <PolarRadiusAxis domain={[0, 100]} />
                <Radar
                  name="Score"
                  dataKey="score"
                  stroke="hsl(var(--primary))"
                  fill="hsl(var(--primary))"
                  fillOpacity={0.6}
                />
              </RadarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Right: Explanation */}
        <div className="space-y-4">
          {/* Reasons */}
          <div className="bg-background p-4 rounded-lg border">
            <h4 className="font-semibold mb-3 flex items-center gap-2">
              <TrendingUp className="h-4 w-4 text-blue-600" />
              Key Factors
            </h4>
            <ul className="space-y-2">
              {recommendation.explanation.reasons.map((reason, idx) => (
                <li key={idx} className="text-sm flex items-start gap-2">
                  <ArrowRight className="h-4 w-4 text-primary mt-0.5 flex-shrink-0" />
                  <span>{reason}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* Strengths */}
          <div className="bg-background p-4 rounded-lg border">
            <h4 className="font-semibold mb-3 flex items-center gap-2">
              <CheckCircle className="h-4 w-4 text-green-600" />
              Strengths
            </h4>
            <ul className="space-y-2">
              {recommendation.explanation.strengths.map((strength, idx) => (
                <li key={idx} className="text-sm flex items-start gap-2">
                  <CheckCircle className="h-4 w-4 text-green-600 mt-0.5 flex-shrink-0" />
                  <span>{strength}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* Weaknesses */}
          {recommendation.explanation.weaknesses.length > 0 && (
            <div className="bg-background p-4 rounded-lg border">
              <h4 className="font-semibold mb-3 flex items-center gap-2">
                <AlertTriangle className="h-4 w-4 text-yellow-600" />
                Areas of Concern
              </h4>
              <ul className="space-y-2">
                {recommendation.explanation.weaknesses.map((weakness, idx) => (
                  <li key={idx} className="text-sm flex items-start gap-2">
                    <AlertTriangle className="h-4 w-4 text-yellow-600 mt-0.5 flex-shrink-0" />
                    <span>{weakness}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Next Steps */}
          <div className="bg-primary/10 p-4 rounded-lg border border-primary/20">
            <h4 className="font-semibold mb-3 flex items-center gap-2">
              <Target className="h-4 w-4 text-primary" />
              Recommended Next Steps
            </h4>
            <ol className="space-y-2">
              {recommendation.explanation.next_steps.map((step, idx) => (
                <li key={idx} className="text-sm flex items-start gap-2">
                  <span className="font-semibold text-primary">{idx + 1}.</span>
                  <span>{step}</span>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </div>
    </div>
  );
}
