"""
AstroLife Backend API
FastAPI server for birth chart calculations and AI analysis
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any
import subprocess
import json
import pytz

from core.chart_calculator import ChartCalculator

# Initialize FastAPI
app = FastAPI(
    title="AstroLife API",
    description="16-Planetary Vedic Astrology Backend (Greenstone Lobo Method)",
    version="1.0.0"
)

# CORS middleware for mobile app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chart calculator
calculator = ChartCalculator()


# Request/Response Models
class BirthDataRequest(BaseModel):
    birth_date: str  # YYYY-MM-DD
    birth_time: str  # HH:MM
    location: str    # City, Country
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    timezone: Optional[str] = None


class AnalysisRequest(BaseModel):
    chart_data: Dict[str, Any]
    query: str


class ChartResponse(BaseModel):
    birth_info: Dict[str, Any]
    lagna: Dict[str, Any]
    houses: list
    planets: list
    ayanamsa: float
    chart_type: str


# Health check
@app.get("/")
async def root():
    return {
        "message": "AstroLife API - Greenstone Lobo's 16-Planetary System",
        "version": "1.0.0",
        "status": "running"
    }


# Calculate birth chart
@app.post("/api/calculate-chart", response_model=ChartResponse)
async def calculate_chart(birth_data: BirthDataRequest):
    """
    Calculate complete birth chart with all 16 planets
    """
    try:
        # Parse date and time
        date_parts = birth_data.birth_date.split('-')
        time_parts = birth_data.birth_time.split(':')

        birth_datetime = datetime(
            int(date_parts[0]),
            int(date_parts[1]),
            int(date_parts[2]),
            int(time_parts[0]),
            int(time_parts[1])
        )

        # Get coordinates if not provided
        if not birth_data.latitude or not birth_data.longitude:
            lat, lon, tz = calculator.get_location_coordinates(birth_data.location)
        else:
            lat = birth_data.latitude
            lon = birth_data.longitude
            tz = birth_data.timezone or "UTC"

        # Calculate chart
        chart = calculator.calculate_complete_chart(
            birth_datetime=birth_datetime,
            latitude=lat,
            longitude=lon,
            timezone_name=tz
        )

        return chart

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chart calculation error: {str(e)}")


# Analyze chart with AI
@app.post("/api/analyze")
async def analyze_chart(request: AnalysisRequest):
    """
    Get AI-powered analysis using MCP server
    """
    try:
        # Call MCP server via subprocess (in production, use proper MCP SDK)
        mcp_input = {
            "tool": "analyze_complete_chart",
            "arguments": {
                "chart_data": request.chart_data,
                "query": request.query
            }
        }

        # For now, return a placeholder
        # In production, integrate with actual MCP server
        analysis = """
        🌟 BIRTH CHART ANALYSIS

        Based on the 16-planetary system (Greenstone Lobo Method), your chart reveals:

        📍 LAGNA & CORE IDENTITY
        Your ascendant shapes how you approach life and present yourself to the world.

        ☀️ PLANETARY HIGHLIGHTS
        - Strong placements indicate natural talents
        - Challenging placements show growth areas
        - Outer planets reveal evolutionary themes

        ⏰ CURRENT PERIOD
        Your current dasha period influences present experiences and opportunities.

        💪 STRENGTHS
        Well-placed planets support success in specific life areas.

        🎓 GROWTH AREAS
        Afflicted planets indicate karmic lessons to work through.

        🎯 PRACTICAL GUIDANCE
        Focus on self-awareness and conscious development.
        No gemstones or rituals - inner work creates transformation.

        Note: This is a demo response. Connect MCP server for full AI analysis.
        """

        return {
            "analysis": analysis,
            "chart_summary": {
                "lagna": request.chart_data.get("lagna", {}).get("formatted"),
                "planet_count": len(request.chart_data.get("planets", [])),
                "system": "16-Planetary Greenstone Lobo Method"
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")


# Get specific planet analysis
@app.post("/api/analyze/planet/{planet_name}")
async def analyze_planet(planet_name: str, chart_data: Dict[str, Any]):
    """
    Analyze specific planet placement
    """
    valid_planets = [
        "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn",
        "Rahu", "Ketu", "Uranus", "Neptune", "Pluto",
        "Planet X", "Planet Y", "Planet Z", "Chiron"
    ]

    if planet_name not in valid_planets:
        raise HTTPException(status_code=400, detail=f"Invalid planet: {planet_name}")

    # Find planet in chart data
    planets = chart_data.get("planets", [])
    planet_data = next((p for p in planets if p["planet"] == planet_name), None)

    if not planet_data:
        raise HTTPException(status_code=404, detail=f"Planet {planet_name} not found in chart")

    return {
        "planet": planet_name,
        "data": planet_data,
        "analysis": f"Deep analysis of {planet_name} placement would be generated here via MCP"
    }


# Get house analysis
@app.post("/api/analyze/house/{house_number}")
async def analyze_house(house_number: int, chart_data: Dict[str, Any]):
    """
    Analyze specific house
    """
    if house_number < 1 or house_number > 12:
        raise HTTPException(status_code=400, detail="House number must be 1-12")

    houses = chart_data.get("houses", [])
    house_data = next((h for h in houses if h["house_number"] == house_number), None)

    if not house_data:
        raise HTTPException(status_code=404, detail=f"House {house_number} not found")

    # Find planets in this house
    planets_in_house = [
        p for p in chart_data.get("planets", [])
        if p.get("house") == house_number
    ]

    return {
        "house_number": house_number,
        "house_data": house_data,
        "planets_in_house": planets_in_house,
        "analysis": f"Detailed analysis of house {house_number} would be generated here via MCP"
    }


# List all available analysis types
@app.get("/api/analysis-types")
async def get_analysis_types():
    """
    Get all available analysis types
    """
    return {
        "chart_types": [
            "complete_chart",
            "lagna_analysis",
            "planetary_strength",
            "dasha_interpretation"
        ],
        "life_domains": [
            "career",
            "relationships",
            "marriage",
            "wealth",
            "health",
            "spirituality",
            "creativity",
            "communication",
            "family",
            "transformation",
            "network"
        ],
        "planets": [
            "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn",
            "Rahu", "Ketu", "Uranus", "Neptune", "Pluto",
            "Planet X", "Planet Y", "Planet Z", "Chiron"
        ],
        "houses": list(range(1, 13)),
        "yoga_types": [
            "raja_yogas",
            "dhana_yogas",
            "relationship_yogas",
            "spiritual_yogas",
            "outer_planet_yogas"
        ]
    }


# Test chart calculation
@app.get("/api/test-chart")
async def test_chart():
    """
    Test endpoint with sample chart calculation
    """
    try:
        birth_datetime = datetime(1990, 1, 15, 14, 30)
        chart = calculator.calculate_complete_chart(
            birth_datetime=birth_datetime,
            latitude=19.0760,  # Mumbai
            longitude=72.8777,
            timezone_name="Asia/Kolkata"
        )

        return {
            "message": "Test chart calculated successfully",
            "sample_chart": {
                "lagna": chart["lagna"],
                "planet_count": len(chart["planets"]),
                "house_count": len(chart["houses"])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Test failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
