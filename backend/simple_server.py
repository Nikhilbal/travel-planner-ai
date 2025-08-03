#!/usr/bin/env python3
"""
Simplified Travel Planner AI Backend
FastAPI server with dummy data for demonstration
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

from dummy_apis import (
    DummyFlightAPI, 
    DummyHotelAPI, 
    DummyFoodAPI, 
    DummyAttractionsAPI
)

app = FastAPI(title="Travel Planner AI API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TripRequest(BaseModel):
    destination: str
    origin: str = "New York"
    start_date: str
    end_date: str
    budget: float
    duration: int
    preferences: List[str] = []

class TripResponse(BaseModel):
    success: bool
    itinerary: str = None
    error: str = None
    timestamp: str
    user_input: Dict[str, Any]

def generate_itinerary(trip_data: Dict[str, Any]) -> str:
    """Generate a comprehensive travel itinerary using dummy data"""
    
    destination = trip_data['destination']
    origin = trip_data['origin']
    start_date = trip_data['start_date']
    end_date = trip_data['end_date']
    budget = trip_data['budget']
    duration = trip_data['duration']
    
    # Get data from dummy APIs
    flights = DummyFlightAPI.search_flights(origin, destination, start_date, end_date, budget)
    hotels = DummyHotelAPI.search_hotels(destination, start_date, end_date, budget, duration)
    food = DummyFoodAPI.get_food_recommendations(destination, budget, duration)
    attractions = DummyAttractionsAPI.get_attractions(destination, budget, duration)
    
    # Generate comprehensive itinerary
    itinerary = f"""
🌍 TRAVEL PLANNER AI - YOUR PERSONALIZED ITINERARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 DESTINATION: {destination}
🛫 DEPARTURE: {origin}
📅 DATES: {start_date} to {end_date} ({duration} days)
💰 BUDGET: ${budget:,}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✈️ FLIGHT RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET OPTION:
   • {flights['flights'][0]['airline']} {flights['flights'][0]['flight_number']}
   • Departure: {flights['flights'][0]['departure_time']} | Arrival: {flights['flights'][0]['arrival_time']}
   • Duration: {flights['flights'][0]['duration']} | Layovers: {flights['flights'][0]['layovers']}
   • Price: ${flights['flights'][0]['price']}

💎 PREMIUM OPTION:
   • {flights['flights'][-1]['airline']} {flights['flights'][-1]['flight_number']}
   • Departure: {flights['flights'][-1]['departure_time']} | Arrival: {flights['flights'][-1]['arrival_time']}
   • Duration: {flights['flights'][-1]['duration']} | Layovers: {flights['flights'][-1]['layovers']}
   • Price: ${flights['flights'][-1]['price']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏨 ACCOMMODATION RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET CHOICE:
   • {hotels['hotels'][0]['name']} ({hotels['hotels'][0]['star_rating']}⭐)
   • Location: {hotels['hotels'][0]['location']} ({hotels['hotels'][0]['distance_to_center']} from center)
   • Price: ${hotels['hotels'][0]['price_per_night']}/night | Total: ${hotels['hotels'][0]['total_cost']}
   • Rating: {hotels['hotels'][0]['rating']}/10

🌟 MID-RANGE CHOICE:
   • {hotels['hotels'][len(hotels['hotels'])//2]['name']} ({hotels['hotels'][len(hotels['hotels'])//2]['star_rating']}⭐)
   • Location: {hotels['hotels'][len(hotels['hotels'])//2]['location']} ({hotels['hotels'][len(hotels['hotels'])//2]['distance_to_center']} from center)
   • Price: ${hotels['hotels'][len(hotels['hotels'])//2]['price_per_night']}/night | Total: ${hotels['hotels'][len(hotels['hotels'])//2]['total_cost']}
   • Rating: {hotels['hotels'][len(hotels['hotels'])//2]['rating']}/10

💎 LUXURY CHOICE:
   • {hotels['hotels'][-1]['name']} ({hotels['hotels'][-1]['star_rating']}⭐)
   • Location: {hotels['hotels'][-1]['location']} ({hotels['hotels'][-1]['distance_to_center']} from center)
   • Price: ${hotels['hotels'][-1]['price_per_night']}/night | Total: ${hotels['hotels'][-1]['total_cost']}
   • Rating: {hotels['hotels'][-1]['rating']}/10

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 DAY-BY-DAY ITINERARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌅 DAY 1: ARRIVAL & EXPLORATION
   🌅 Morning (9:00-12:00): Arrive and check into hotel
      • Recommended: {hotels['hotels'][1]['name']}
      • Get oriented with the city center
   
   🍴 Lunch (12:00-14:00): {food['recommendations']['casual_dining'][0]['name']}
      • Cuisine: {food['recommendations']['casual_dining'][0]['cuisine']}
      • Specialty: {food['recommendations']['casual_dining'][0]['specialties'][0]}
      • Cost: ~${food['recommendations']['casual_dining'][0]['average_cost']}
   
   🌞 Afternoon (14:00-18:00): {attractions['attractions']['must_see'][0]['name']}
      • {attractions['attractions']['must_see'][0]['description']}
      • Time needed: {attractions['attractions']['must_see'][0]['time_needed']}
      • Entry fee: ${attractions['attractions']['must_see'][0]['entry_fee']}
   
   🍽️ Dinner (19:00-21:00): {food['recommendations']['street_food'][0]['name']}
      • Experience: {food['recommendations']['street_food'][0]['why_special']}
      • Cost: ~${food['recommendations']['street_food'][0]['average_cost']}
   
   🌆 Evening (21:00+): Explore {attractions['attractions']['hidden_gems'][0]['name']}
      • {attractions['attractions']['hidden_gems'][0]['description']}

🌅 DAY 2: CULTURE & CUISINE
   🌅 Morning (9:00-12:00): {attractions['attractions']['must_see'][1]['name']}
      • {attractions['attractions']['must_see'][1]['description']}
      • Best time: {attractions['attractions']['must_see'][1]['best_time']}
      • Entry fee: ${attractions['attractions']['must_see'][1]['entry_fee']}
   
   🍴 Lunch (12:00-14:00): {food['recommendations']['local_specialties'][0]['name']}
      • Cuisine: {food['recommendations']['local_specialties'][0]['cuisine']}
      • Why special: {food['recommendations']['local_specialties'][0]['why_special']}
      • Cost: ~${food['recommendations']['local_specialties'][0]['average_cost']}
   
   🌞 Afternoon (14:00-18:00): {attractions['attractions']['activities'][0]['name']}
      • {attractions['attractions']['activities'][0]['description']}
      • Duration: {attractions['attractions']['activities'][0]['time_needed']}
      • Cost: ${attractions['attractions']['activities'][0]['entry_fee']}
   
   🍽️ Dinner (19:00-21:00): {food['recommendations']['casual_dining'][1]['name']}
      • Cuisine: {food['recommendations']['casual_dining'][1]['cuisine']}
      • Location: {food['recommendations']['casual_dining'][1]['location']}
      • Cost: ~${food['recommendations']['casual_dining'][1]['average_cost']}
   
   🌆 Evening (21:00+): Relax at {attractions['attractions']['hidden_gems'][1]['name']}
      • {attractions['attractions']['hidden_gems'][1]['description']}

🌅 DAY 3: ADVENTURE & DISCOVERY
   🌅 Morning (9:00-12:00): {attractions['attractions']['free_activities'][0]['name']}
      • {attractions['attractions']['free_activities'][0]['description']}
      • Best time: {attractions['attractions']['free_activities'][0]['best_time']}
      • Cost: FREE!
   
   🍴 Lunch (12:00-14:00): {food['recommendations']['street_food'][1]['name']}
      • Specialties: {', '.join(food['recommendations']['street_food'][1]['specialties'])}
      • Best time: {food['recommendations']['street_food'][1]['best_time']}
      • Cost: ~${food['recommendations']['street_food'][1]['average_cost']}
   
   🌞 Afternoon (14:00-18:00): {attractions['attractions']['activities'][1]['name']}
      • {attractions['attractions']['activities'][1]['description']}
      • Duration: {attractions['attractions']['activities'][1]['time_needed']}
      • Cost: ${attractions['attractions']['activities'][1]['entry_fee']}
   
   🍽️ Dinner (19:00-21:00): {food['recommendations']['fine_dining'][0]['name']}
      • Cuisine: {food['recommendations']['fine_dining'][0]['cuisine']}
      • Why special: {food['recommendations']['fine_dining'][0]['why_special']}
      • Cost: ~${food['recommendations']['fine_dining'][0]['average_cost']} (splurge!)
   
   🌆 Evening (21:00+): Free time for shopping or relaxation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET BREAKDOWN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✈️ FLIGHTS:
   • Budget option: ${flights['flights'][0]['price']}
   • Premium option: ${flights['flights'][-1]['price']}

🏨 ACCOMMODATION (per night):
   • Budget: ${hotels['hotels'][0]['price_per_night']} x {duration} nights = ${hotels['hotels'][0]['total_cost']}
   • Mid-range: ${hotels['hotels'][1]['price_per_night']} x {duration} nights = ${hotels['hotels'][1]['total_cost']}
   • Luxury: ${hotels['hotels'][-1]['price_per_night']} x {duration} nights = ${hotels['hotels'][-1]['total_cost']}

🍽️ FOOD (estimated per day):
   • Budget meals: $30-50/day
   • Mixed dining: $50-80/day  
   • Fine dining: $80-150/day

🎯 ACTIVITIES:
   • Free activities: $0
   • Paid attractions: $15-40 each
   • Premium experiences: $50-100 each

💡 MONEY-SAVING TIPS:
   • Book flights 6-8 weeks in advance
   • Consider mid-week travel for lower costs
   • Mix street food with restaurant meals
   • Look for free walking tours
   • Use public transportation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 TRAVEL TIPS FOR {destination.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

• Best time to visit attractions: Early morning or late afternoon
• Local transportation: Use public transport for authentic experience
• Cultural etiquette: Research local customs and tipping practices
• Emergency contacts: Keep important numbers saved in your phone
• Travel insurance: Highly recommended for international trips

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ Generated by Travel Planner AI
🤖 Powered by Multi-Agent System | 🧠 GroqAI LLaMA-3
📅 Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Have an amazing trip! 🌟
"""
    
    return itinerary

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Travel Planner AI Backend is running!", "status": "healthy"}

@app.post("/plan-trip", response_model=TripResponse)
async def plan_trip(trip_request: TripRequest):
    """Main endpoint to plan a trip"""
    
    try:
        # Convert request to dictionary
        user_input = trip_request.dict()
        
        # Generate the itinerary
        itinerary = generate_itinerary(user_input)
        
        return TripResponse(
            success=True,
            itinerary=itinerary,
            timestamp=datetime.now().isoformat(),
            user_input=user_input
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trip planning failed: {str(e)}")

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "backend": "simplified",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    # For local development
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
