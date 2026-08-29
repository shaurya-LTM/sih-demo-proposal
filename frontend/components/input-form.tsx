"use client";

import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { parsePrompt, analyzeComplete } from "@/services/api";
import { CategoryEnum, NormalizedInput } from "@/types";
import { MessageSquare, FileText, MessageCircle } from "lucide-react";
import { ProgressiveChat } from "./progressive-chat";

const formSchema = z.object({
  // Personal Information
  name: z.string().min(2, "Name must be at least 2 characters"),
  age: z.number().min(18, "Must be at least 18 years old").max(100),
  gender: z.enum(["Male", "Female", "Other"]),
  caste: z.enum(["General", "OBC", "SC", "ST", "EWS"]),

  // Business Information
  budget: z.number().min(1000, "Budget must be at least ₹1,000"),
  category: z.string().min(1, "Category is required"),
  location: z.string().min(2, "Location is required"),
  time_horizon_years: z.number().min(1).max(30),

  // Optional fields
  revenue: z.number().optional(),
  cost: z.number().optional(),
  risk_level: z.enum(["Low", "Medium", "High"]).optional(),
  land_available: z.boolean().optional(),
  business_size: z.enum(["Small", "Medium", "Large"]).optional(),
  phone: z.string().optional(),
  email: z.string().email().optional().or(z.literal("")),
  education: z.string().optional(),
  experience_years: z.number().min(0).optional(),
});

type FormData = z.infer<typeof formSchema>;

interface InputFormProps {
  onSubmit: (data: any) => void;
  onLoadingChange: (loading: boolean) => void;
}

export function InputForm({ onSubmit, onLoadingChange }: InputFormProps) {
  const [mode, setMode] = useState<"prompt" | "form" | "progressive">("progressive");
  const [prompt, setPrompt] = useState("");
  const [error, setError] = useState("");

  const {
    register,
    handleSubmit,
    formState: { errors },
    setValue,
    reset,
  } = useForm<FormData>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      time_horizon_years: 5,
      age: 25,
    },
  });

  const fillDemoData = () => {
    setValue("name", "Rajesh Kumar");
    setValue("age", 28);
    setValue("gender", "Male");
    setValue("caste", "OBC");
    setValue("budget", 500000);
    setValue("category", "Dairy");
    setValue("location", "Pune");
    setValue("time_horizon_years", 5);
    setValue("phone", "+91 9876543210");
    setValue("email", "rajesh.kumar@example.com");
    setValue("education", "Graduate");
    setValue("experience_years", 3);
    setValue("revenue", 150000);
    setValue("cost", 80000);
    setValue("business_size", "Small");
    setValue("land_available", true);
  };

  const handlePromptSubmit = async () => {
    console.log("Prompt submitted:", prompt);
    if (!prompt.trim()) {
      setError("Please enter a prompt");
      return;
    }

    setError("");
    onLoadingChange(true);

    try {
      console.log("Parsing prompt...");
      const parseResult = await parsePrompt(prompt);
      console.log("Parse result:", parseResult);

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

      console.log("Analyzing...");
      const analysis = await analyzeComplete(parseResult.normalized_input);
      console.log("Analysis complete:", analysis);
      onSubmit(analysis);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : "Analysis failed. Please try again.";
      setError(errorMessage);
      console.error("Error details:", err);
    } finally {
      onLoadingChange(false);
    }
  };

  const handleFormSubmit = async (data: FormData) => {
    console.log("Form submitted with data:", data);
    setError("");
    onLoadingChange(true);

    try {
      const normalizedInput: NormalizedInput = {
        name: data.name,
        age: data.age,
        gender: data.gender as any,
        caste: data.caste as any,
        budget: data.budget,
        category: data.category as CategoryEnum,
        location: data.location,
        time_horizon_years: data.time_horizon_years,
        revenue: data.revenue,
        cost: data.cost,
        risk_level: data.risk_level,
        land_available: data.land_available,
        business_size: data.business_size,
        phone: data.phone,
        email: data.email || undefined,
        education: data.education,
        experience_years: data.experience_years,
      };

      console.log("Sending to API:", normalizedInput);
      const analysis = await analyzeComplete(normalizedInput);
      console.log("Analysis received:", analysis);
      onSubmit(analysis);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : "Analysis failed. Please try again.";
      setError(errorMessage);
      console.error("Error details:", err);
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
            onClick={() => setMode("progressive")}
            className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-md transition-colors ${
              mode === "progressive"
                ? "bg-primary text-primary-foreground"
                : "bg-muted text-muted-foreground hover:bg-muted/80"
            }`}
          >
            <MessageCircle className="h-5 w-5" />
            AI Chat (Guided)
          </button>
          <button
            onClick={() => setMode("prompt")}
            className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-md transition-colors ${
              mode === "prompt"
                ? "bg-primary text-primary-foreground"
                : "bg-muted text-muted-foreground hover:bg-muted/80"
            }`}
          >
            <MessageSquare className="h-5 w-5" />
            Quick Prompt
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
            Manual Form
          </button>
        </div>

        {error && (
          <div className="bg-destructive/10 text-destructive px-4 py-3 rounded-md mb-4">
            {error}
          </div>
        )}

        {/* Progressive Chat Mode */}
        {mode === "progressive" && (
          <ProgressiveChat onComplete={onSubmit} onLoadingChange={onLoadingChange} />
        )}

        {/* Prompt Mode */}
        {mode === "prompt" && (
          <div className="space-y-4">
            {/* Demo Prompts */}
            <div className="bg-muted/50 rounded-md p-4 space-y-3">
              <p className="text-sm font-medium text-muted-foreground">Try these examples:</p>
              <div className="space-y-2">
                <button
                  type="button"
                  onClick={() => setPrompt("I am Priya Sharma, 28 year old female from Mumbai. I belong to SC category and have ₹8 lakh budget to start a dairy business.")}
                  className="w-full text-left text-sm px-3 py-2 bg-background hover:bg-accent rounded border text-foreground transition-colors"
                >
                  🐄 Dairy Business in Mumbai (₹8 Lakh)
                </button>
                <button
                  type="button"
                  onClick={() => setPrompt("My name is Rajesh Kumar, 35 year old male from Pune. OBC category with ₹15 lakh to invest in agriculture business.")}
                  className="w-full text-left text-sm px-3 py-2 bg-background hover:bg-accent rounded border text-foreground transition-colors"
                >
                  🌾 Agriculture in Pune (₹15 Lakh)
                </button>
                <button
                  type="button"
                  onClick={() => setPrompt("I am Amit Patel, 32 year old male from Bangalore. General category with 25 lakh budget for food processing business.")}
                  className="w-full text-left text-sm px-3 py-2 bg-background hover:bg-accent rounded border text-foreground transition-colors"
                >
                  🍲 Food Processing in Bangalore (₹25 Lakh)
                </button>
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">
                Describe your business idea (include your name, age, gender, category, budget, and location)
              </label>
              <textarea
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                placeholder="Example: My name is Rajesh Kumar, I am 28 years old, male, OBC category. I have ₹5 lakh and want to start a dairy business near Pune."
                className="w-full min-h-[140px] px-3 py-2 border rounded-md bg-background"
              />
              <p className="text-xs text-muted-foreground mt-2">
                💡 Tip: Include your full name, age, gender (male/female/other), category (General/OBC/SC/ST/EWS), budget, business type, and location for better results.
              </p>
            </div>
            <button
              onClick={handlePromptSubmit}
              className="w-full bg-primary text-primary-foreground px-6 py-3 rounded-md hover:bg-primary/90 transition-colors font-medium"
            >
              Analyze with AI
            </button>
          </div>
        )}

        {/* Form Mode */}
        {mode === "form" && (
          <form onSubmit={handleSubmit(handleFormSubmit)} className="space-y-6">
            {/* Demo Data Button */}
            <div className="flex justify-end">
              <button
                type="button"
                onClick={fillDemoData}
                className="text-sm px-4 py-2 bg-secondary text-secondary-foreground rounded-md hover:bg-secondary/80 transition-colors"
              >
                📝 Fill Demo Data
              </button>
            </div>

            {/* Personal Information Section */}
            <div className="space-y-4">
              <h3 className="text-lg font-semibold border-b pb-2">Personal Information</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium mb-2">Full Name *</label>
                  <input
                    type="text"
                    {...register("name")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="Enter your full name"
                  />
                  {errors.name && (
                    <p className="text-sm text-destructive mt-1">{errors.name.message}</p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Age *</label>
                  <input
                    type="number"
                    {...register("age", { valueAsNumber: true })}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="25"
                  />
                  {errors.age && (
                    <p className="text-sm text-destructive mt-1">{errors.age.message}</p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Gender *</label>
                  <select
                    {...register("gender")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                  >
                    <option value="">Select gender</option>
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                    <option value="Other">Other</option>
                  </select>
                  {errors.gender && (
                    <p className="text-sm text-destructive mt-1">{errors.gender.message}</p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Category/Caste *</label>
                  <select
                    {...register("caste")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                  >
                    <option value="">Select category</option>
                    <option value="General">General</option>
                    <option value="OBC">OBC</option>
                    <option value="SC">SC</option>
                    <option value="ST">ST</option>
                    <option value="EWS">EWS</option>
                  </select>
                  {errors.caste && (
                    <p className="text-sm text-destructive mt-1">{errors.caste.message}</p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Phone Number</label>
                  <input
                    type="tel"
                    {...register("phone")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="+91 9876543210"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Email</label>
                  <input
                    type="email"
                    {...register("email")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="your.email@example.com"
                  />
                  {errors.email && (
                    <p className="text-sm text-destructive mt-1">{errors.email.message}</p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Education</label>
                  <input
                    type="text"
                    {...register("education")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="e.g., 12th Pass, Graduate"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Experience (years)</label>
                  <input
                    type="number"
                    {...register("experience_years", { valueAsNumber: true })}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                    placeholder="0"
                  />
                </div>
              </div>
            </div>

            {/* Business Information Section */}
            <div className="space-y-4">
              <h3 className="text-lg font-semibold border-b pb-2">Business Information</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium mb-2">Budget (₹) *</label>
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
                  <label className="block text-sm font-medium mb-2">Business Category *</label>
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

                <div>
                  <label className="block text-sm font-medium mb-2">Risk Level</label>
                  <select
                    {...register("risk_level")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                  >
                    <option value="">Select risk level</option>
                    <option value="Low">Low</option>
                    <option value="Medium">Medium</option>
                    <option value="High">High</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium mb-2">Business Size</label>
                  <select
                    {...register("business_size")}
                    className="w-full px-3 py-2 border rounded-md bg-background"
                  >
                    <option value="">Select size</option>
                    <option value="Small">Small</option>
                    <option value="Medium">Medium</option>
                    <option value="Large">Large</option>
                  </select>
                </div>

                <div className="flex items-center space-x-2 md:col-span-2">
                  <input
                    type="checkbox"
                    id="land_available"
                    {...register("land_available")}
                    className="h-4 w-4"
                  />
                  <label htmlFor="land_available" className="text-sm font-medium">
                    I have land available for this business
                  </label>
                </div>
              </div>
            </div>

            <button
              type="submit"
              disabled={Object.keys(errors).length > 0}
              className="w-full bg-primary text-primary-foreground px-6 py-3 rounded-md hover:bg-primary/90 transition-colors font-medium disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Analyze Business Opportunity
            </button>

            {/* Show validation errors */}
            {Object.keys(errors).length > 0 && (
              <div className="bg-destructive/10 text-destructive px-4 py-3 rounded-md text-sm">
                <p className="font-semibold mb-1">Please fix the following errors:</p>
                <ul className="list-disc list-inside space-y-1">
                  {Object.entries(errors).map(([field, error]) => (
                    <li key={field}>
                      <strong>{field}</strong>: {error?.message?.toString()}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </form>
        )}
      </div>
    </div>
  );
}
