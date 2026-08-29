"use client";

import { SchemeAnalysis } from "@/types";
import { formatCurrency, getScoreBadgeColor } from "@/lib/utils";
import { Award, CheckCircle, XCircle } from "lucide-react";
import { useState } from "react";

interface SchemePanelProps {
  schemes: SchemeAnalysis;
}

export function SchemePanel({ schemes }: SchemePanelProps) {
  const [expandedScheme, setExpandedScheme] = useState<string | null>(null);

  return (
    <div className="bg-card rounded-lg border p-6 shadow-sm">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-xl font-semibold flex items-center gap-2">
          <Award className="h-5 w-5 text-primary" />
          Government Schemes
        </h3>
        <div className="flex items-center gap-4">
          <span className={`px-3 py-1 rounded-full text-sm font-medium ${getScoreBadgeColor(schemes.scheme_score)}`}>
            Score: {schemes.scheme_score}/100
          </span>
          <span className="px-3 py-1 rounded-full text-sm font-medium bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">
            {schemes.total_schemes_matched} Eligible
          </span>
        </div>
      </div>

      {schemes.eligible_schemes.length === 0 ? (
        <div className="text-center py-8 text-muted-foreground">
          <XCircle className="h-12 w-12 mx-auto mb-2 opacity-50" />
          <p>No eligible schemes found for your profile.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {schemes.eligible_schemes.slice(0, 10).map((scheme) => (
            <div
              key={scheme.id}
              className="bg-background rounded-lg border p-4 hover:shadow-md transition-shadow cursor-pointer"
              onClick={() => setExpandedScheme(expandedScheme === scheme.id ? null : scheme.id)}
            >
              <div className="flex items-start justify-between mb-2">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    {scheme.eligibility_met ? (
                      <CheckCircle className="h-4 w-4 text-green-600" />
                    ) : (
                      <XCircle className="h-4 w-4 text-red-600" />
                    )}
                    <h4 className="font-semibold">{scheme.name}</h4>
                  </div>
                  <div className="flex items-center gap-2 text-sm text-muted-foreground">
                    <span className="px-2 py-0.5 bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200 rounded text-xs">
                      {scheme.category}
                    </span>
                    <span className="px-2 py-0.5 bg-purple-100 text-purple-800 dark:bg-purple-900 dark:text-purple-200 rounded text-xs">
                      {scheme.state}
                    </span>
                  </div>
                </div>
                <div className="text-right">
                  <span className={`px-2 py-1 rounded text-xs font-medium ${getScoreBadgeColor(scheme.match_score)}`}>
                    {scheme.match_score.toFixed(0)}%
                  </span>
                </div>
              </div>

              {expandedScheme === scheme.id && (
                <div className="mt-3 pt-3 border-t space-y-2">
                  <div>
                    <p className="text-sm font-medium mb-1">Description</p>
                    <p className="text-sm text-muted-foreground">{scheme.description}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium mb-1">Benefits</p>
                    <p className="text-sm text-muted-foreground">{scheme.benefits}</p>
                  </div>
                  <div className="flex gap-4">
                    <div>
                      <p className="text-sm font-medium">Investment Range</p>
                      <p className="text-sm text-muted-foreground">
                        {formatCurrency(scheme.investment_min)} - {formatCurrency(scheme.investment_max)}
                      </p>
                    </div>
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
