import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function formatCurrency(amount: number): string {
  if (amount >= 10000000) {
    return `₹${(amount / 10000000).toFixed(2)} Cr`;
  } else if (amount >= 100000) {
    return `₹${(amount / 100000).toFixed(2)} L`;
  } else {
    return `₹${amount.toLocaleString('en-IN')}`;
  }
}

export function getRecommendationColor(category: string): string {
  switch (category) {
    case "Highly Suitable":
      return "text-green-600 dark:text-green-400";
    case "Suitable":
      return "text-blue-600 dark:text-blue-400";
    case "Needs Evaluation":
      return "text-yellow-600 dark:text-yellow-400";
    case "Not Recommended":
      return "text-red-600 dark:text-red-400";
    default:
      return "text-gray-600 dark:text-gray-400";
  }
}

export function getScoreBadgeColor(score: number): string {
  if (score >= 90) return "bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200";
  if (score >= 75) return "bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200";
  if (score >= 60) return "bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200";
  return "bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200";
}
