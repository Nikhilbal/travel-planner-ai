#!/usr/bin/env python3
"""
Travel Planner AI - CrewAI Multi-Agent System
Main orchestration file for the travel planning crew
"""

import os
import json
import yaml
from datetime import datetime, timedelta
from typing import Dict, Any, List

from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

from dummy_apis import (
    DummyFlightAPI, 
    DummyHotelAPI, 
    DummyFoodAPI, 
    DummyAttractionsAPI,
    api_call_with_fallback
)

# Initialize Groq LLM
def get_groq_llm():
    """Initialize Groq LLM with API key from environment"""
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is required")
    
    return ChatGroq(
        groq_api_key=api_key,
        model_name="llama3-70b-8192",  # or "mixtral-8x7b-32768"
        temperature=0.7,
        max_tokens=4096
    )

# Custom Tools for each agent
class FlightSearchTool(BaseTool):
    name: str = "flight_search"
    description: str = "Search for flight options with different price ranges"
    
    def _run(self, origin: str, destination: str, departure_date: str, return_date: str, budget: float) -> str:
        """Search for flights using dummy API (replaceable with Skyscanner)"""
        try:
            results = DummyFlightAPI.search_flights(origin, destination, departure_date, return_date, budget)
            return json.dumps(results, indent=2)
        except Exception as e:
            return f"Flight search error: {str(e)}"

class HotelSearchTool(BaseTool):
    name: str = "hotel_search"
    description: str = "Search for hotel accommodations across different budget ranges"
    
    def _run(self, destination: str, checkin_date: str, checkout_date: str, budget: float, duration: int) -> str:
        """Search for hotels using dummy API (replaceable with Booking.com)"""
        try:
            results = DummyHotelAPI.search_hotels(destination, checkin_date, checkout_date, budget, duration)
            return json.dumps(results, indent=2)
        except Exception as e:
            return f"Hotel search error: {str(e)}"

class FoodRecommendationTool(BaseTool):
    name: str = "food_recommendations"
    description: str = "Get food and restaurant recommendations for different budgets"
    
    def _run(self, destination: str, budget: float, duration: int) -> str:
        """Get food recommendations using dummy API (replaceable with Google Places)"""
        try:
            results = DummyFoodAPI.get_food_recommendations(destination, budget, duration)
            return json.dumps(results, indent=2)
        except Exception as e:
            return f"Food recommendations error: {str(e)}"

class AttractionsSearchTool(BaseTool):
    name: str = "attractions_search"
    description: str = "Search for tourist attractions, activities, and hidden gems"
    
    def _run(self, destination: str, budget: float, duration: int) -> str:
        """Get attractions using dummy API (replaceable with Google Places)"""
        try:
            results = DummyAttractionsAPI.get_attractions(destination, budget, duration)
            return json.dumps(results, indent=2)
        except Exception as e:
            return f"Attractions search error: {str(e)}"

class BudgetCalculatorTool(BaseTool):
    name: str = "budget_calculator"
    description: str = "Calculate comprehensive trip costs and budget breakdown"
    
    def _run(self, flight_data: str, hotel_data: str, food_data: str, attractions_data: str, budget: float) -> str:
        """Calculate budget breakdown from all gathered data"""
        try:
            # Parse input data
            flights = json.loads(flight_data) if flight_data else {}
            hotels = json.loads(hotel_data) if hotel_data else {}
            food = json.loads(food_data) if food_data else {}
            attractions = json.loads(attractions_data) if attractions_data else {}
            
            # Calculate costs
            flight_costs = [f["price"] for f in flights.get("flights", [])]
            hotel_costs = [h["total_cost"] for h in hotels.get("hotels", [])]
            
            budget_breakdown = {
                "total_budget": budget,
                "transportation": {
                    "flights": {
                        "budget_option": min(flight_costs) if flight_costs else 0,
                        "mid_range_option": sorted(flight_costs)[len(flight_costs)//2] if flight_costs else 0,
                        "premium_option": max(flight_costs) if flight_costs else 0
                    },
                    "local_transport": budget * 0.05  # 5% for local transport
                },
                "accommodation": {
                    "budget_option": min(hotel_costs) if hotel_costs else 0,
                    "mid_range_option": sorted(hotel_costs)[len(hotel_costs)//2] if hotel_costs else 0,
                    "luxury_option": max(hotel_costs) if hotel_costs else 0
                },
                "food_and_dining": {
                    "daily_budget": budget * 0.25 / 7,  # 25% of budget for food
                    "street_food_day": 15,
                    "casual_dining_day": 35,
                    "fine_dining_day": 80
                },
                "activities_and_attractions": {
                    "free_activities": 0,
                    "paid_attractions": budget * 0.15,  # 15% for activities
                    "premium_experiences": budget * 0.25
                },
                "miscellaneous": {
                    "shopping": budget * 0.10,
                    "tips_and_extras": budget * 0.05,
                    "emergency_buffer": budget * 0.10
                },
                "optimization_tips": [
                    "Book flights in advance for better prices",
                    "Consider mid-week travel for lower costs",
                    "Mix street food with restaurant meals",
                    "Look for free walking tours and activities",
                    "Use public transportation when possible"
                ]
            }
            
            return json.dumps(budget_breakdown, indent=2)
        except Exception as e:
            return f"Budget calculation error: {str(e)}"

class TravelPlannerCrew:
    """Main Travel Planner Crew orchestrator"""
    
    def __init__(self):
        self.llm = get_groq_llm()
        self.agents = self._create_agents()
        self.tools = self._create_tools()
        
    def _create_tools(self):
        """Create all tools for the agents"""
        return {
            'flight_search': FlightSearchTool(),
            'hotel_search': HotelSearchTool(),
            'food_recommendations': FoodRecommendationTool(),
            'attractions_search': AttractionsSearchTool(),
            'budget_calculator': BudgetCalculatorTool()
        }
        
    def _create_agents(self):
        """Create all agents with their configurations"""
        
        # Load agent configurations
        with open('agents.yaml', 'r') as f:
            agent_configs = yaml.safe_load(f)
        
        agents = {}
        
        # Flight Search Agent
        agents['flight_search'] = Agent(
            role=agent_configs['flight_search_agent']['role'],
            goal=agent_configs['flight_search_agent']['goal'],
            backstory=agent_configs['flight_search_agent']['backstory'],
            tools=[self.tools['flight_search']],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Hotel Search Agent
        agents['hotel_search'] = Agent(
            role=agent_configs['hotel_search_agent']['role'],
            goal=agent_configs['hotel_search_agent']['goal'],
            backstory=agent_configs['hotel_search_agent']['backstory'],
            tools=[self.tools['hotel_search']],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Food Agent
        agents['food'] = Agent(
            role=agent_configs['food_agent']['role'],
            goal=agent_configs['food_agent']['goal'],
            backstory=agent_configs['food_agent']['backstory'],
            tools=[self.tools['food_recommendations']],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Sightseeing Agent
        agents['sightseeing'] = Agent(
            role=agent_configs['sightseeing_agent']['role'],
            goal=agent_configs['sightseeing_agent']['goal'],
            backstory=agent_configs['sightseeing_agent']['backstory'],
            tools=[self.tools['attractions_search']],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Budget Agent
        agents['budget'] = Agent(
            role=agent_configs['budget_agent']['role'],
            goal=agent_configs['budget_agent']['goal'],
            backstory=agent_configs['budget_agent']['backstory'],
            tools=[self.tools['budget_calculator']],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Planner Agent (Main Coordinator)
        agents['planner'] = Agent(
            role=agent_configs['planner_agent']['role'],
            goal=agent_configs['planner_agent']['goal'],
            backstory=agent_configs['planner_agent']['backstory'],
            tools=[],  # Planner coordinates but doesn't use tools directly
            llm=self.llm,
            verbose=True,
            allow_delegation=True
        )
        
        return agents
    
    def _create_tasks(self, user_input: Dict[str, Any]):
        """Create tasks with user input parameters"""
        
        # Load task configurations
        with open('tasks.yaml', 'r') as f:
            task_configs = yaml.safe_load(f)
        
        # Extract user parameters
        destination = user_input.get('destination', 'Paris')
        origin = user_input.get('origin', 'New York')
        start_date = user_input.get('start_date', '2024-06-01')
        end_date = user_input.get('end_date', '2024-06-07')
        budget = float(user_input.get('budget', 2000))
        duration = user_input.get('duration', 7)
        preferences = user_input.get('preferences', [])
        
        tasks = []
        
        # Flight Search Task
        flight_task = Task(
            description=task_configs['flight_search_task']['description'].format(
                origin=origin,
                destination=destination,
                start_date=start_date,
                end_date=end_date,
                budget=budget
            ),
            expected_output=task_configs['flight_search_task']['expected_output'],
            agent=self.agents['flight_search']
        )
        tasks.append(flight_task)
        
        # Hotel Search Task
        hotel_task = Task(
            description=task_configs['hotel_search_task']['description'].format(
                destination=destination,
                duration=duration,
                start_date=start_date,
                budget=budget
            ),
            expected_output=task_configs['hotel_search_task']['expected_output'],
            agent=self.agents['hotel_search']
        )
        tasks.append(hotel_task)
        
        # Food Recommendations Task
        food_task = Task(
            description=task_configs['food_recommendations_task']['description'].format(
                destination=destination,
                budget=budget,
                duration=duration
            ),
            expected_output=task_configs['food_recommendations_task']['expected_output'],
            agent=self.agents['food']
        )
        tasks.append(food_task)
        
        # Sightseeing Task
        sightseeing_task = Task(
            description=task_configs['sightseeing_task']['description'].format(
                destination=destination,
                duration=duration,
                budget=budget
            ),
            expected_output=task_configs['sightseeing_task']['expected_output'],
            agent=self.agents['sightseeing']
        )
        tasks.append(sightseeing_task)
        
        # Budget Calculation Task
        budget_task = Task(
            description=task_configs['budget_calculation_task']['description'].format(
                destination=destination,
                duration=duration,
                budget=budget
            ),
            expected_output=task_configs['budget_calculation_task']['expected_output'],
            agent=self.agents['budget'],
            context=[flight_task, hotel_task, food_task, sightseeing_task]
        )
        tasks.append(budget_task)
        
        # Main Itinerary Planning Task
        itinerary_task = Task(
            description=task_configs['itinerary_planning_task']['description'].format(
                destination=destination,
                start_date=start_date,
                end_date=end_date,
                duration=duration,
                budget=budget
            ),
            expected_output=task_configs['itinerary_planning_task']['expected_output'],
            agent=self.agents['planner'],
            context=[flight_task, hotel_task, food_task, sightseeing_task, budget_task]
        )
        tasks.append(itinerary_task)
        
        return tasks
    
    def plan_trip(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        """Main method to plan a trip using the crew"""
        
        try:
            # Create tasks with user input
            tasks = self._create_tasks(user_input)
            
            # Create and run the crew
            crew = Crew(
                agents=list(self.agents.values()),
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )
            
            # Execute the crew
            result = crew.kickoff()
            
            return {
                "success": True,
                "itinerary": result,
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input
            }

# FastAPI web server for the backend
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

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

# Initialize the crew
travel_crew = None

@app.on_event("startup")
async def startup_event():
    """Initialize the travel crew on startup"""
    global travel_crew
    try:
        travel_crew = TravelPlannerCrew()
        print("Travel Planner Crew initialized successfully!")
    except Exception as e:
        print(f"Failed to initialize Travel Crew: {e}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Travel Planner AI Backend is running!", "status": "healthy"}

@app.post("/plan-trip", response_model=TripResponse)
async def plan_trip(trip_request: TripRequest):
    """Main endpoint to plan a trip"""
    
    if not travel_crew:
        raise HTTPException(status_code=500, detail="Travel crew not initialized")
    
    try:
        # Convert request to dictionary
        user_input = trip_request.dict()
        
        # Plan the trip
        result = travel_crew.plan_trip(user_input)
        
        return TripResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trip planning failed: {str(e)}")

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "crew_initialized": travel_crew is not None,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    # For local development
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
