"""
Sightseeing Agent - Specialized in discovering attractions, activities, and experiences
Integrates with Google Places API and provides detailed attraction recommendations with optimal timing
"""

import os
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools.api_tools import AttractionsSearchTool

class SightseeingAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.4
        )
        
        self.attractions_search_tool = AttractionsSearchTool()
        
        self.agent = Agent(
            role="Local Attractions Expert",
            goal="Discover must-visit places, attractions, and experiences with optimal timing and regional considerations",
            backstory="""You are a seasoned local tourism expert with extensive knowledge of destinations worldwide. 
            You excel at uncovering both popular attractions and hidden gems, understanding the best times to visit 
            each location to avoid crowds and maximize enjoyment. You have deep insights into local customs, seasonal 
            variations, opening hours, and cultural significance of various sites. You specialize in creating 
            time-efficient sightseeing plans that balance must-see attractions with authentic local experiences.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            tools=[self.attractions_search_tool],
            max_iter=2
        )
    
    def discover_attractions(self, travel_data: dict) -> dict:
        """
        Discover attractions and activities based on travel requirements and preferences
        """
        prompt = f"""
        Discover the best attractions and activities for the following travel requirements:
        
        Destination: {travel_data.get('destination')}
        Travel Dates: {travel_data.get('start_date')} to {travel_data.get('end_date')}
        Duration: {travel_data.get('trip_duration')} days
        Number of Travelers: {travel_data.get('travelers')}
        Budget: ${travel_data.get('budget')}
        Activities Budget (estimated 25% of total): ${travel_data.get('budget', 0) * 0.25}
        
        Preferences: {travel_data.get('preferences', {})}
        
        Use the attractions_search tool to find options and provide comprehensive recommendations including:
        
        1. **Must-Visit Attractions** (Top 5-7 based on trip duration):
           - Historical and cultural landmarks
           - Iconic viewpoints and photo spots
           - Museums and galleries
           - Architectural marvels
           - Natural attractions
        
        2. **Hidden Gems and Local Favorites**:
           - Off-the-beaten-path locations
           - Local markets and neighborhoods
           - Authentic cultural experiences
           - Scenic spots known mainly to locals
        
        3. **Activity Categories**:
           - Outdoor activities and nature experiences
           - Cultural and educational activities
           - Entertainment and nightlife options
           - Shopping districts and markets
           - Relaxation and wellness spots
        
        For each attraction/activity, provide:
        - Detailed description and significance
        - Best time to visit (hour, day of week, season)
        - Expected duration and entry costs
        - Crowd levels and peak times to avoid
        - Photography opportunities and restrictions
        - Accessibility information
        - Nearby complementary attractions
        - Transportation options and parking
        - Local tips and insider knowledge
        
        4. **Regional and Seasonal Considerations**:
        - Weather impact on outdoor activities
        - Local holidays or events during travel dates
        - Seasonal opening hours or closures
        - Cultural etiquette and dress codes
        - Language considerations and communication tips
        
        5. **Time-Optimized Groupings**:
        - Group nearby attractions by geographic area
        - Suggest optimal daily combinations
        - Consider opening hours and travel time between locations
        - Include buffer time for meals and rest
        
        6. **Alternative Options**:
        - Indoor alternatives for bad weather
        - Budget-friendly alternatives to expensive attractions
        - Family-friendly vs adult-oriented options
        - Active vs relaxed activity options
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive attraction recommendations with optimal timing and regional insights"
        }
    
    def create_daily_schedules(self, attractions_data: dict, travel_data: dict) -> dict:
        """
        Create optimized daily sightseeing schedules
        """
        prompt = f"""
        Create optimized daily sightseeing schedules based on the following information:
        
        Available Attractions: {attractions_data}
        Travel Duration: {travel_data.get('trip_duration')} days
        Destination: {travel_data.get('destination')}
        Traveler Count: {travel_data.get('travelers')}
        Preferences: {travel_data.get('preferences', {})}
        
        Create day-by-day schedules that:
        1. **Optimize Geographic Efficiency**:
           - Group attractions by area/district
           - Minimize travel time between locations
           - Consider public transportation routes
        
        2. **Balance Activity Levels**:
           - Mix active and relaxed activities
           - Include adequate rest periods
           - Vary indoor/outdoor activities
        
        3. **Consider Optimal Timing**:
           - Schedule attractions at their best visiting times
           - Avoid peak crowd hours where possible
           - Account for opening/closing hours
           - Include meal breaks at appropriate times
        
        4. **Provide Flexibility**:
           - Include backup indoor options for bad weather
           - Suggest optional activities for extra time
           - Provide alternative routes for different interests
        
        5. **Include Practical Information**:
           - Transportation methods between locations
           - Estimated costs for each day
           - Recommended gear or preparations
           - Emergency contact information
        
        Format as detailed daily itineraries with specific times, locations, and practical tips.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Detailed daily sightseeing schedules with optimal timing and practical information"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
