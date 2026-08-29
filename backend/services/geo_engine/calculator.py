"""
Geospatial Engine
Performs location resolution, distance calculations, and facility matching
"""

import json
import os
import math
from typing import List, Tuple, Optional, Dict, Any
from models.schemas import GeoAnalysis, Facility, Coordinates, NormalizedInput


class GeoEngine:
    """Geospatial calculations using Haversine formula"""

    def __init__(self):
        # Load data
        data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")

        with open(os.path.join(data_dir, "locations.json"), "r") as f:
            self.locations = json.load(f)["locations"]

        with open(os.path.join(data_dir, "facilities.json"), "r") as f:
            self.facilities = json.load(f)["facilities"]

        # Create location lookup
        self.location_map = {
            loc["city"].lower(): loc for loc in self.locations
        }

    def analyze_location(self, normalized_input: NormalizedInput) -> GeoAnalysis:
        """
        Analyze location and find nearby facilities

        Returns:
        - Resolved coordinates
        - Nearby facilities (within 50km)
        - Geo score based on accessibility
        """
        location = normalized_input.location.lower()

        # Resolve location
        location_data = self.resolve_location(location)
        if not location_data:
            # Fallback to first location if not found
            location_data = self.locations[0]

        coords = Coordinates(
            latitude=location_data["latitude"],
            longitude=location_data["longitude"]
        )

        # Find nearby facilities
        nearby = self.find_nearby_facilities(
            coords.latitude,
            coords.longitude,
            max_distance_km=50,
            max_results=20
        )

        # Calculate geo score
        geo_score = self.calculate_geo_score(nearby)

        # Determine accessibility rating
        accessibility_rating = self._get_accessibility_rating(geo_score)

        return GeoAnalysis(
            location=location_data["city"],
            state=location_data["state"],
            coordinates=coords,
            nearby_facilities=nearby,
            geo_score=round(geo_score, 2),
            accessibility_rating=accessibility_rating
        )

    def resolve_location(self, location: str) -> Optional[Dict[str, Any]]:
        """Resolve location name to coordinates and state"""
        location_lower = location.lower()
        return self.location_map.get(location_lower)

    def find_nearby_facilities(
        self,
        latitude: float,
        longitude: float,
        max_distance_km: float = 50,
        max_results: int = 20
    ) -> List[Facility]:
        """
        Find facilities near the given coordinates

        Uses Haversine formula for distance calculation
        """
        nearby = []

        for facility in self.facilities:
            distance = self.calculate_distance(
                latitude,
                longitude,
                facility["latitude"],
                facility["longitude"]
            )

            if distance <= max_distance_km:
                nearby.append({
                    "facility": facility,
                    "distance": distance
                })

        # Sort by distance
        nearby.sort(key=lambda x: x["distance"])

        # Convert to Facility objects
        result = []
        for item in nearby[:max_results]:
            fac = item["facility"]
            result.append(Facility(
                name=fac["name"],
                type=fac["type"],
                distance_km=round(item["distance"], 2),
                coordinates=Coordinates(
                    latitude=fac["latitude"],
                    longitude=fac["longitude"]
                )
            ))

        return result

    def calculate_distance(
        self,
        lat1: float,
        lon1: float,
        lat2: float,
        lon2: float
    ) -> float:
        """
        Calculate distance between two points using Haversine formula

        Returns distance in kilometers
        """
        # Earth's radius in kilometers
        R = 6371.0

        # Convert degrees to radians
        lat1_rad = math.radians(lat1)
        lon1_rad = math.radians(lon1)
        lat2_rad = math.radians(lat2)
        lon2_rad = math.radians(lon2)

        # Haversine formula
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad

        a = (math.sin(dlat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        distance = R * c
        return distance

    def calculate_geo_score(self, facilities: List[Facility]) -> float:
        """
        Calculate geo accessibility score (0-100)

        Factors:
        - Number of facilities (40%)
        - Diversity of facility types (30%)
        - Average distance (30%)
        """
        if not facilities:
            return 0.0

        # Facility count score (normalize to 0-100, 20 facilities = 100)
        count_score = min(100, (len(facilities) / 20) * 100)

        # Diversity score (unique facility types)
        unique_types = len(set(f.type for f in facilities))
        diversity_score = min(100, (unique_types / 5) * 100)  # 5 types = 100

        # Distance score (closer is better, 5km avg = 100, 50km avg = 0)
        avg_distance = sum(f.distance_km for f in facilities) / len(facilities)
        distance_score = max(0, 100 - ((avg_distance - 5) / 45) * 100)

        # Weighted combination
        geo_score = (
            count_score * 0.40 +
            diversity_score * 0.30 +
            distance_score * 0.30
        )

        return max(0, min(100, geo_score))

    def _get_accessibility_rating(self, score: float) -> str:
        """Convert geo score to rating"""
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Moderate"
        else:
            return "Limited"


# Global instance
geo_engine = GeoEngine()
