"use client";

import { NormalizedInput } from "@/types";
import { formatCurrency } from "@/lib/utils";
import { User, MapPin, Calendar, Briefcase, UserCircle, Award, Phone, Mail } from "lucide-react";

interface UserSummaryProps {
  input: NormalizedInput;
}

export function UserSummary({ input }: UserSummaryProps) {
  return (
    <div className="space-y-4">
      {/* Personal Information Card */}
      <div className="bg-card rounded-lg border p-6 shadow-sm">
        <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
          <UserCircle className="h-5 w-5 text-primary" />
          Personal Information
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <p className="text-sm text-muted-foreground">Full Name</p>
            <p className="text-lg font-semibold">{input.name}</p>
          </div>

          <div>
            <p className="text-sm text-muted-foreground">Age</p>
            <p className="text-lg font-semibold">{input.age} years</p>
          </div>

          <div>
            <p className="text-sm text-muted-foreground">Gender</p>
            <p className="text-lg font-semibold">{input.gender}</p>
          </div>

          <div>
            <p className="text-sm text-muted-foreground">Category</p>
            <p className="text-lg font-semibold">{input.caste}</p>
          </div>

          {input.phone && (
            <div className="flex items-start gap-2">
              <Phone className="h-4 w-4 text-muted-foreground mt-1" />
              <div>
                <p className="text-sm text-muted-foreground">Phone</p>
                <p className="text-base font-medium">{input.phone}</p>
              </div>
            </div>
          )}

          {input.email && (
            <div className="flex items-start gap-2">
              <Mail className="h-4 w-4 text-muted-foreground mt-1" />
              <div>
                <p className="text-sm text-muted-foreground">Email</p>
                <p className="text-base font-medium">{input.email}</p>
              </div>
            </div>
          )}

          {input.education && (
            <div>
              <p className="text-sm text-muted-foreground">Education</p>
              <p className="text-base font-medium">{input.education}</p>
            </div>
          )}

          {input.experience_years !== undefined && (
            <div>
              <p className="text-sm text-muted-foreground">Experience</p>
              <p className="text-base font-medium">{input.experience_years} years</p>
            </div>
          )}
        </div>
      </div>

      {/* Business Profile Card */}
      <div className="bg-card rounded-lg border p-6 shadow-sm">
        <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
          <Briefcase className="h-5 w-5 text-primary" />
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
              <Award className="h-5 w-5 text-primary" />
            </div>
            <div>
              <p className="text-sm text-muted-foreground">Business Type</p>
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

          {input.business_size && (
            <div className="flex items-start gap-3">
              <div className="p-2 bg-primary/10 rounded-lg">
                <Briefcase className="h-5 w-5 text-primary" />
              </div>
              <div>
                <p className="text-sm text-muted-foreground">Business Size</p>
                <p className="text-lg font-semibold">{input.business_size}</p>
              </div>
            </div>
          )}

          {input.land_available !== undefined && (
            <div className="flex items-start gap-3">
              <div className="p-2 bg-primary/10 rounded-lg">
                <MapPin className="h-5 w-5 text-primary" />
              </div>
              <div>
                <p className="text-sm text-muted-foreground">Land Status</p>
                <p className="text-lg font-semibold">
                  {input.land_available ? "Available" : "Not Available"}
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
