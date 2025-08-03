"""
Hotel Agent - Specialized in finding accommodation options across different budget ranges
Integrates with hotel booking APIs and provides detailed accommodation recommendations
"""

import os
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools.api_tools import HotelSearchTool

class HotelAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.3
        )
        
        self.hotel_search_tool = HotelSearchTool()
        
        self.agent = Agent(
            role="Accommodation Specialist",
            goal="Find suitable hotels across different budget ranges with optimal locations, amenities, and value for money",
            backstory="""You are a hospitality expert with deep knowledge of accommodation options worldwide. 
            You understand how to match travelers with perfect accommodations based on their budget, preferences, 
            location needs, and travel style. You have extensive experience with hotel booking platforms, 
            understand seasonal pricing patterns, and know how to identify the best value options in any destination. 
            You consider factors like location convenience, amenities, guest reviews, and hidden costs.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            tools=[self.hotel_search_tool],
            max_iter=2
        )
    
    def search_hotels(self, travel_data: dict) -> dict:
        """
        Search for hotel options across different budget categories
        """
        accommodation_budget = travel_data.get('budget', 0) * 0.35  # 35% of total budget for accommodation
        
        prompt = f"""
        Search for accommodation options for the following travel requirements:
        
        Destination: {travel_data.get('destination')}
        Check-in Date: {travel_data.get('start_date')}
        Check-out Date: {travel_data.get('end_date')}
        Duration: {travel_data.get('trip_duration')} nights
        Number of Travelers: {travel_data.get('travelers')}
        Total Budget: ${travel_data.get('budget')}
        Accommodation Budget: ${accommodation_budget}
        Budget per night: ${accommodation_budget / travel_data.get('trip_duration', 1)}
        
        Preferences: {travel_data.get('preferences', {})}
        
        Use the hotel_search tool to find options across all budget categories and provide:
        
        1. **Budget Options** (20% of accommodation budget):
           - Best value hostels or budget hotels
           - Essential amenities and location analysis
           - Safety and cleanliness considerations
        
        2. **Mid-Range Options** (50% of accommodation budget):
           - Hotels with good balance of comfort and value
           - Location convenience for major attractions
           - Amenities that enhance the travel experience
        
        3. **Luxury Options** (30% of accommodation budget):
           - Premium hotels with exceptional service
           - Unique experiences and top-tier amenities
           - Special packages or perks
        
        For each category, provide:
        - Top 2-3 recommendations with detailed analysis
        - Location advantages and transportation access
        - Amenities breakdown and value assessment
        - Guest review highlights and potential concerns
        - Booking tips and best rate strategies
        - Alternative options for different travel styles
        
        Consider factors like:
        - Proximity to major attractions and transportation
        - Safety of the neighborhood
        - Included amenities (WiFi, breakfast, gym, etc.)
        - Cancellation policies and flexibility
        - Local area restaurants and services
        - Unique features or experiences offered
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive hotel recommendations across budget categories with detailed analysis"
        }
    
    def analyze_location_convenience(self, hotel_options: dict, attractions: list) -> dict:
        """
        Analyze hotel locations relative to planned attractions and activities
        """
        prompt = f"""
        Analyze the location convenience of the following hotel options relative to planned attractions:
        
        Hotel Options: {hotel_options}
        Planned Attractions: {attractions}
        
        Provide analysis including:
        1. Transportation costs and time from each hotel to major attractions
        2. Walkability scores and nearby amenities
        3. Public transportation access and convenience
        4. Safety considerations for different neighborhoods
        5. Local dining and shopping options near each hotel
        6. Overall location recommendation based on itinerary efficiency
        
        Rank hotels by location convenience and provide clear reasoning.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Location convenience analysis with hotel rankings and transportation insights"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
