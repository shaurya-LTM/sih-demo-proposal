"use client";

import { useEffect, useRef } from "react";
import { GeoAnalysis } from "@/types";
import { getScoreBadgeColor } from "@/lib/utils";
import { MapPin } from "lucide-react";

interface GeoPanelProps {
  geo: GeoAnalysis;
}

export function GeoPanel({ geo }: GeoPanelProps) {
  const mapRef = useRef<any>(null);
  const mapContainerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (typeof window === "undefined" || !mapContainerRef.current) return;

    // Dynamic import of Leaflet to avoid SSR issues
    import("leaflet").then((L) => {
      if (mapRef.current) {
        mapRef.current.remove();
      }

      const map = L.map(mapContainerRef.current!).setView(
        [geo.coordinates.latitude, geo.coordinates.longitude],
        11
      );

      L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: '© OpenStreetMap contributors',
      }).addTo(map);

      // Add main location marker
      L.marker([geo.coordinates.latitude, geo.coordinates.longitude])
        .addTo(map)
        .bindPopup(`<b>${geo.location}</b><br>${geo.state}`)
        .openPopup();

      // Add facility markers
      geo.nearby_facilities.slice(0, 15).forEach((facility) => {
        const icon = L.divIcon({
          html: `<div style="background-color: #3b82f6; width: 10px; height: 10px; border-radius: 50%; border: 2px solid white;"></div>`,
          className: "",
          iconSize: [10, 10],
        });

        L.marker([facility.coordinates.latitude, facility.coordinates.longitude], { icon })
          .addTo(map)
          .bindPopup(`<b>${facility.name}</b><br>Type: ${facility.type}<br>Distance: ${facility.distance_km.toFixed(1)} km`);
      });

      mapRef.current = map;
    });

    return () => {
      if (mapRef.current) {
        mapRef.current.remove();
      }
    };
  }, [geo]);

  // Group facilities by type
  const facilityByType = geo.nearby_facilities.reduce((acc, facility) => {
    if (!acc[facility.type]) acc[facility.type] = [];
    acc[facility.type].push(facility);
    return acc;
  }, {} as Record<string, typeof geo.nearby_facilities>);

  return (
    <div className="bg-card rounded-lg border p-6 shadow-sm">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-xl font-semibold flex items-center gap-2">
          <MapPin className="h-5 w-5 text-primary" />
          Geospatial Analysis
        </h3>
        <div className="flex items-center gap-4">
          <span className={`px-3 py-1 rounded-full text-sm font-medium ${getScoreBadgeColor(geo.geo_score)}`}>
            Score: {geo.geo_score}/100
          </span>
          <span className="px-3 py-1 rounded-full text-sm font-medium bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200">
            {geo.accessibility_rating}
          </span>
        </div>
      </div>

      {/* Map */}
      <div className="mb-6">
        <div ref={mapContainerRef} className="h-[400px] rounded-lg border" />
      </div>

      {/* Facilities Table */}
      <div>
        <h4 className="text-sm font-semibold mb-3">
          Nearby Facilities ({geo.nearby_facilities.length} found)
        </h4>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {Object.entries(facilityByType).map(([type, facilities]) => (
            <div key={type} className="bg-background p-4 rounded-lg border">
              <h5 className="font-semibold mb-2">{type}</h5>
              <p className="text-2xl font-bold text-primary">{facilities.length}</p>
              <p className="text-sm text-muted-foreground">
                Avg: {(facilities.reduce((sum, f) => sum + f.distance_km, 0) / facilities.length).toFixed(1)} km
              </p>
            </div>
          ))}
        </div>

        {/* Detailed List */}
        <div className="mt-4 max-h-[300px] overflow-y-auto">
          <table className="w-full text-sm">
            <thead className="border-b sticky top-0 bg-card">
              <tr>
                <th className="text-left p-2">Facility Name</th>
                <th className="text-left p-2">Type</th>
                <th className="text-right p-2">Distance</th>
              </tr>
            </thead>
            <tbody>
              {geo.nearby_facilities.slice(0, 20).map((facility, idx) => (
                <tr key={idx} className="border-b">
                  <td className="p-2">{facility.name}</td>
                  <td className="p-2">
                    <span className="px-2 py-1 bg-muted rounded text-xs">{facility.type}</span>
                  </td>
                  <td className="p-2 text-right">{facility.distance_km.toFixed(1)} km</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
