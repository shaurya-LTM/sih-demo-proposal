"use client";

import { FinancialMetrics } from "@/types";
import { formatCurrency, getScoreBadgeColor } from "@/lib/utils";
import { TrendingUp, DollarSign, PiggyBank, BarChart3 } from "lucide-react";
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

interface FinancialPanelProps {
  financial: FinancialMetrics;
}

export function FinancialPanel({ financial }: FinancialPanelProps) {
  // Prepare projection data
  const projectionYears = 5;
  const projectionData = Array.from({ length: projectionYears }, (_, i) => ({
    year: `Year ${i + 1}`,
    profit: financial.annual_profit * (i + 1),
    revenue: financial.annual_revenue,
    cost: financial.annual_cost,
  }));

  return (
    <div className="bg-card rounded-lg border p-6 shadow-sm">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-xl font-semibold flex items-center gap-2">
          <BarChart3 className="h-5 w-5 text-primary" />
          Financial Analysis
        </h3>
        <span className={`px-3 py-1 rounded-full text-sm font-medium ${getScoreBadgeColor(financial.financial_score)}`}>
          Score: {financial.financial_score}/100
        </span>
      </div>

      {/* Key Metrics Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
        <div className="bg-background p-4 rounded-lg border">
          <div className="flex items-center gap-2 mb-2">
            <DollarSign className="h-4 w-4 text-green-600" />
            <p className="text-sm text-muted-foreground">Annual Revenue</p>
          </div>
          <p className="text-2xl font-bold">{formatCurrency(financial.annual_revenue)}</p>
        </div>

        <div className="bg-background p-4 rounded-lg border">
          <div className="flex items-center gap-2 mb-2">
            <TrendingUp className="h-4 w-4 text-blue-600" />
            <p className="text-sm text-muted-foreground">Annual Profit</p>
          </div>
          <p className="text-2xl font-bold">{formatCurrency(financial.annual_profit)}</p>
        </div>

        <div className="bg-background p-4 rounded-lg border">
          <div className="flex items-center gap-2 mb-2">
            <PiggyBank className="h-4 w-4 text-purple-600" />
            <p className="text-sm text-muted-foreground">ROI</p>
          </div>
          <p className="text-2xl font-bold">{financial.roi_percentage.toFixed(1)}%</p>
        </div>

        <div className="bg-background p-4 rounded-lg border">
          <div className="flex items-center gap-2 mb-2">
            <BarChart3 className="h-4 w-4 text-orange-600" />
            <p className="text-sm text-muted-foreground">Payback Period</p>
          </div>
          <p className="text-2xl font-bold">{financial.payback_years.toFixed(1)} yrs</p>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Cumulative Profit Chart */}
        <div>
          <h4 className="text-sm font-semibold mb-3">Profit Projection</h4>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={projectionData}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
              <XAxis dataKey="year" className="text-xs" />
              <YAxis className="text-xs" />
              <Tooltip
                contentStyle={{
                  backgroundColor: "hsl(var(--card))",
                  border: "1px solid hsl(var(--border))",
                }}
                formatter={(value: number) => formatCurrency(value)}
              />
              <Legend />
              <Line
                type="monotone"
                dataKey="profit"
                stroke="hsl(var(--primary))"
                strokeWidth={2}
                name="Cumulative Profit"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Revenue vs Cost Chart */}
        <div>
          <h4 className="text-sm font-semibold mb-3">Revenue vs Cost Breakdown</h4>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={[{ name: "Annual", revenue: financial.annual_revenue, cost: financial.annual_cost }]}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
              <XAxis dataKey="name" className="text-xs" />
              <YAxis className="text-xs" />
              <Tooltip
                contentStyle={{
                  backgroundColor: "hsl(var(--card))",
                  border: "1px solid hsl(var(--border))",
                }}
                formatter={(value: number) => formatCurrency(value)}
              />
              <Legend />
              <Bar dataKey="revenue" fill="#10b981" name="Revenue" />
              <Bar dataKey="cost" fill="#ef4444" name="Cost" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
