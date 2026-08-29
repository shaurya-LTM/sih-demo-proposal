"use client";

import { NormalizedInput } from "@/types";
import { formatCurrency } from "@/lib/utils";
import { User, MapPin, Calendar, Briefcase } from "lucide-react";

interface UserSummaryProps {
  input: NormalizedInput;
}

export function UserSummary({ input }: UserSummaryProps) {
  return (
    <div className="bg-card rounded-lg border p-6 shadow-sm">
      <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
        <User className="h-5 w-5 text-primary" />
        Business Profile
      </h3>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="flex items-start gap-3">
          <div className="p-2 bg-primary/10 rounded-lg">
            <Briefcase className="h-5 w-5 text-primary" />
          </div>
          <div>
            <p className="text-sm text-muted-foreground">Investment</p>
            <p className="text-lg font-semibold">{formatCurrency(input.budget)}</p>
          </div>
        </div>

        <div className="flex items-start gap-3">
          <div className="p-2 bg-primary/10 rounded-lg">
            <Briefcase className="h-5 w-5 text-primary" />
          </div>
          <div>
            <p className="text-sm text-muted-foreground">Category</p>
            <p className="text-lg font-semibold">{input.category}</p>
          </div>
        </div>

        <div className="flex items-start gap-3">
          <div className="p-2 bg-primary/10 rounded-lg">
            <MapPin className="h-5 w-5 text-primary" />
          </div>
          <div>
            <p className="text-sm text-muted-foreground">Location</p>
            <p className="text-lg font-semibold">
              {input.location}
              {input.state && `, ${input.state}`}
            </p>
          </div>
        </div>

        <div className="flex items-start gap-3">
          <div className="p-2 bg-primary/10 rounded-lg">
            <Calendar className="h-5 w-5 text-primary" />
          </div>
          <div>
            <p className="text-sm text-muted-foreground">Time Horizon</p>
            <p className="text-lg font-semibold">{input.time_horizon_years} years</p>
          </div>
        </div>
      </div>
    </div>
  );
}
