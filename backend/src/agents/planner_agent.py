"""
Planner Agent - Main orchestrator for travel planning
Coordinates all other agents and creates the final comprehensive itinerary
"""

import os
from crewai import Agent
from langchain.llms import OpenAI
from langchain_openai import ChatOpenAI

class PlannerAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7
        )
        
        self.agent = Agent(
            role="Travel Planner Coordinator",
            goal="Orchestrate the entire travel planning process and create comprehensive, well-structured itineraries that optimize time, budget, and experiences",
            backstory="""You are an experienced travel coordinator with over 15 years of expertise in creating 
            detailed, personalized travel plans. You excel at synthesizing information from multiple sources 
            to create logical, time-efficient itineraries that maximize traveler satisfaction while staying 
            within budget constraints. You understand regional differences, cultural considerations, and 
            optimal timing for activities.""",
            verbose=True,
            allow_delegation=True,
            llm=self.llm,
            max_iter=3,
            memory=True
        )
    
    def create_master_plan(self, travel_data: dict) -> dict:
        """
        Create a comprehensive master travel plan
        """
        prompt = f"""
        Based on the following travel information, create a comprehensive master travel plan:
        
        Destination: {travel_data.get('destination')}
        Origin: {travel_data.get('origin')}
        Travel Dates: {travel_data.get('start_date')} to {travel_data.get('end_date')}
        Duration: {travel_data.get('trip_duration')} days
        Budget: ${travel_data.get('budget')}
        Number of Travelers: {travel_data.get('travelers')}
        Preferences: {travel_data.get('preferences', {})}
        
        Flight Options: {travel_data.get('flights', 'Not yet available')}
        Hotel Options: {travel_data.get('hotels', 'Not yet available')}
        Attractions: {travel_data.get('attractions', 'Not yet available')}
        Restaurants: {travel_data.get('restaurants', 'Not yet available')}
        
        Create a detailed day-by-day itinerary that includes:
        1. Optimal flight selection based on budget and convenience
        2. Hotel recommendation with justification
        3. Daily schedule with specific times and locations
        4. Restaurant recommendations for each meal
        5. Transportation between locations
        6. Buffer time for rest and unexpected delays
        7. Regional considerations (weather, local customs, peak hours)
        8. Budget breakdown by category
        9. Alternative options for different weather conditions
        10. Emergency contacts and important local information
        
        Format the response as a structured JSON with clear sections for each day.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive day-by-day travel itinerary with detailed scheduling and budget breakdown"
        }
    
    def optimize_schedule(self, itinerary_data: dict) -> dict:
        """
        Optimize the travel schedule for efficiency and enjoyment
        """
        prompt = f"""
        Review and optimize the following travel itinerary for maximum efficiency and enjoyment:
        
        Current Itinerary: {itinerary_data}
        
        Please optimize by:
        1. Minimizing travel time between locations
        2. Grouping nearby attractions by day/time
        3. Considering opening hours and peak times
        4. Balancing activity levels throughout the trip
        5. Including adequate rest periods
        6. Optimizing meal times with nearby restaurant options
        7. Considering local transportation schedules
        8. Adding backup plans for weather-dependent activities
        
        Provide the optimized schedule with explanations for major changes.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Optimized travel schedule with efficiency improvements and explanations"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
