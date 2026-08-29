"use client";

import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { parsePrompt, analyzeComplete } from "@/services/api";
import { CategoryEnum, NormalizedInput } from "@/types";
import { MessageSquare, FileText } from "lucide-react";

const formSchema = z.object({
  budget: z.number().min(1000, "Budget must be at least ₹1,000"),
  category: z.string().min(1, "Category is required"),
  location: z.string().min(2, "Location is required"),
  time_horizon_years: z.number().min(1).max(30),
  revenue: z.number().optional(),
  cost: z.number().optional(),
  risk_level: z.enum(["Low", "Medium", "High"]).optional(),
  land_available: z.boolean().optional(),
  business_size: z.enum(["Small", "Medium", "Large"]).optional(),
});

type FormData = z.infer<typeof formSchema>;

interface InputFormProps {
  onSubmit: (data: any) => void;
  onLoadingChange: (loading: boolean) => void;
}

export function InputForm({ onSubmit, onLoadingChange }: InputFormProps) {
  const [mode, setMode] = useState<"prompt" | "form">("prompt");
  const [prompt, setPrompt] = useState("");
  const [error, setError] = useState("");

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<FormData>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      time_horizon_years: 5,
    },
  });

  const handlePromptSubmit = async () => {
    if (!prompt.trim()) {
      setError("Please enter a prompt");
      return;
    }

    setError("");
    onLoadingChange(true);

    try {
      const parseResult = await parsePrompt(prompt);

      if (parseResult.missing_parameters && parseResult.missing_parameters.length > 0) {
        setError(`Missing parameters: ${parseResult.missing_parameters.join(", ")}`);
        onLoadingChange(false);
        return;
      }

      if (!parseResult.normalized_input) {
        setError("Could not parse prompt. Please try the guided form.");
        onLoadingChange(false);
        return;
      }

      const analysis = await analyzeComplete(parseResult.normalized_input);
      onSubmit(analysis);
    } catch (err) {
      setError("Analysis failed. Please try again.");
      console.error(err);
    } finally {
      onLoadingChange(false);
    }
  };

  const handleFormSubmit = async (data: FormData) => {
    setError("");
    onLoadingChange(true);

    try {
      const normalizedInput: NormalizedInput = {
        budget: data.budget,
        category: data.category as CategoryEnum,
        location: data.location,
        time_horizon_years: data.time_horizon_years,
        revenue: data.revenue,
        cost: data.cost,
        risk_level: data.risk_level,
        land_available: data.land_available,
        business_size: data.business_size,
      };

      const analysis = await analyzeComplete(normalizedInput);
      onSubmit(analysis);
    } catch (err) {
      setError("Analysis failed. Please try again.");
      console.error(err);
    } finally {
      onLoadingChange(false);
    }
  };

  const categories = [
    "Agriculture",
    "Dairy",
    "Manufacturing",
    "Services",
    "Food Processing",
    "Retail",
    "Logistics",
  ];

  return (
    <div className="max-w-4xl mx-auto">
      <div className="bg-card rounded-lg border p-6 shadow-sm">
        <h2 className="text-2xl font-bold mb-6">Business Analysis Input</h2>

        {/* Mode Toggle */}
        <div className="flex gap-2 mb-6">
          <button
            onClick={() => setMode("prompt")}
            className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-md transition-colors ${
              mode === "prompt"
                ? "bg-primary text-primary-foreground"
                : "bg-muted text-muted-foreground hover:bg-muted/80"
            }`}
          >
            <MessageSquare className="h-5 w-5" />
            Natural Language
          </button>
          <button
            onClick={() => setMode("form")}
            className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-md transition-colors ${
              mode === "form"
                ? "bg-primary text-primary-foreground"
                : "bg-muted text-muted-foreground hover:bg-muted/80"
            }`}
          >
            <FileText className="h-5 w-5" />
            Guided Form
          </button>
        </div>

        {error && (
          <div className="bg-destructive/10 text-destructive px-4 py-3 rounded-md mb-4">
            {error}
          </div>
        )}

        {/* Prompt Mode */}
        {mode === "prompt" && (
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-2">
                Describe your business idea
              </label>
              <textarea
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                placeholder="Example: I have ₹5 lakh and want to start a dairy business near Pune."
                className="w-full min-h-[120px] px-3 py-2 border rounded-md bg-background"
              />
            </div>
            <button
              onClick={handlePromptSubmit}
              className="w-full bg-primary text-primary-foreground px-6 py-3 rounded-md hover:bg-primary/90 transition-colors font-medium"
            >
              Analyze
            </button>
          </div>
        )}

        {/* Form Mode */}
        {mode === "form" && (
          <form onSubmit={handleSubmit(handleFormSubmit)} className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium mb-2">
                  Budget (₹) *
                </label>
                <input
                  type="number"
                  {...register("budget", { valueAsNumber: true })}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                  placeholder="500000"
                />
                {errors.budget && (
                  <p className="text-sm text-destructive mt-1">{errors.budget.message}</p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Category *</label>
                <select
                  {...register("category")}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                >
                  <option value="">Select category</option>
                  {categories.map((cat) => (
                    <option key={cat} value={cat}>
                      {cat}
                    </option>
                  ))}
                </select>
                {errors.category && (
                  <p className="text-sm text-destructive mt-1">{errors.category.message}</p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Location *</label>
                <input
                  type="text"
                  {...register("location")}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                  placeholder="Pune"
                />
                {errors.location && (
                  <p className="text-sm text-destructive mt-1">{errors.location.message}</p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">
                  Time Horizon (years) *
                </label>
                <input
                  type="number"
                  {...register("time_horizon_years", { valueAsNumber: true })}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                  placeholder="5"
                />
                {errors.time_horizon_years && (
                  <p className="text-sm text-destructive mt-1">
                    {errors.time_horizon_years.message}
                  </p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">
                  Expected Revenue (₹/year)
                </label>
                <input
                  type="number"
                  {...register("revenue", { valueAsNumber: true })}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                  placeholder="Optional"
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">
                  Expected Cost (₹/year)
                </label>
                <input
                  type="number"
                  {...register("cost", { valueAsNumber: true })}
                  className="w-full px-3 py-2 border rounded-md bg-background"
                  placeholder="Optional"
                />
              </div>
            </div>

            <button
              type="submit"
              className="w-full bg-primary text-primary-foreground px-6 py-3 rounded-md hover:bg-primary/90 transition-colors font-medium"
            >
              Analyze
            </button>
          </form>
        )}
      </div>
    </div>
  );
}
