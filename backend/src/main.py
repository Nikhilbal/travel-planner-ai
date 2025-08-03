"""
Travel Planner AI Agent - Main Application
CrewAI-based multi-agent system for comprehensive travel planning
"""

import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, date

# Simplified version - using OpenAI directly
import openai
import json
from datetime import datetime, timedelta
import random

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Travel Planner AI Agent",
    description="Multi-agent travel planning system using CrewAI",
    version="1.0.0"
)

# Configure CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class TravelRequest(BaseModel):
    destination: str
    origin: str
    start_date: date
    end_date: date
    budget: float
    travelers: int = 1
    preferences: Optional[Dict[str, Any]] = {}

class TravelResponse(BaseModel):
    success: bool
    itinerary: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    total_cost: Optional[float] = None

# Initialize OpenAI client
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Travel Planner AI Agent is running!",
        "version": "1.0.0",
        "status": "healthy"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "openai": bool(os.getenv("OPENAI_API_KEY")),
            "crewai": bool(os.getenv("CREWAI_API_KEY")),
            "apis_configured": {
                "skyscanner": bool(os.getenv("SKYSCANNER_API_KEY")),
                "booking": bool(os.getenv("BOOKING_API_KEY")),
                "google_places": bool(os.getenv("GOOGLE_PLACES_API_KEY"))
            }
        }
    }

@app.post("/plan-trip", response_model=TravelResponse)
async def plan_trip(request: TravelRequest):
    """
    Main endpoint to plan a complete trip using multi-agent system
    """
    try:
        # Validate request
        if request.start_date >= request.end_date:
            raise HTTPException(status_code=400, detail="End date must be after start date")
        
        if request.budget <= 0:
            raise HTTPException(status_code=400, detail="Budget must be positive")
        
        # Calculate trip duration
        trip_duration = (request.end_date - request.start_date).days
        
        # Prepare workflow inputs
        workflow_inputs = {
            "destination": request.destination,
            "origin": request.origin,
            "start_date": request.start_date.isoformat(),
            "end_date": request.end_date.isoformat(),
            "budget": request.budget,
            "travelers": request.travelers,
            "trip_duration": trip_duration,
            "preferences": request.preferences or {}
        }
        
        # Generate travel plan using simplified approach
        result = await generate_travel_plan(workflow_inputs)
        
        return TravelResponse(
            success=True,
            itinerary=result.get("itinerary"),
            total_cost=result.get("total_cost")
        )
        
    except Exception as e:
        return TravelResponse(
            success=False,
            error=str(e)
        )

@app.get("/destinations/popular")
async def get_popular_destinations():
    """Get list of popular travel destinations"""
    popular_destinations = [
        {"name": "Paris, France", "code": "PAR", "region": "Europe"},
        {"name": "Tokyo, Japan", "code": "NRT", "region": "Asia"},
        {"name": "New York, USA", "code": "NYC", "region": "North America"},
        {"name": "London, UK", "code": "LHR", "region": "Europe"},
        {"name": "Dubai, UAE", "code": "DXB", "region": "Middle East"},
        {"name": "Singapore", "code": "SIN", "region": "Asia"},
        {"name": "Sydney, Australia", "code": "SYD", "region": "Oceania"},
        {"name": "Barcelona, Spain", "code": "BCN", "region": "Europe"},
        {"name": "Bangkok, Thailand", "code": "BKK", "region": "Asia"},
        {"name": "Rome, Italy", "code": "FCO", "region": "Europe"}
    ]
    return {"destinations": popular_destinations}

@app.get("/trip-history")
async def get_trip_history():
    """Get user's trip planning history (placeholder for memory integration)"""
    # This will be integrated with CrewAI memory in production
    return {"message": "Trip history feature coming soon with CrewAI memory integration"}

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )
