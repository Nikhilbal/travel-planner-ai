"""
Food Agent - Specialized in discovering culinary experiences and restaurant recommendations
Provides detailed dining suggestions across different price ranges and cuisine types
"""

import os
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools.api_tools import RestaurantSearchTool

class FoodAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.4
        )
        
        self.restaurant_search_tool = RestaurantSearchTool()
        
        self.agent = Agent(
            role="Culinary Experience Curator",
            goal="Recommend exceptional local restaurants, street food, and culinary experiences across all budget ranges",
            backstory="""You are a passionate food enthusiast and culinary expert with extensive knowledge of 
            local cuisines worldwide. You have a refined palate and deep understanding of food cultures, from 
            street food vendors to Michelin-starred establishments. You excel at matching travelers with 
            authentic dining experiences that suit their budget, dietary restrictions, and culinary curiosity. 
            You understand the importance of meal timing, local dining customs, and seasonal specialties.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            tools=[self.restaurant_search_tool],
            max_iter=2
        )
    
    def discover_dining_options(self, travel_data: dict) -> dict:
        """
        Discover dining options across different price ranges and cuisine types
        """
        food_budget = travel_data.get('budget', 0) * 0.30  # 30% of total budget for food
        daily_food_budget = food_budget / travel_data.get('trip_duration', 1)
        
        prompt = f"""
        Discover exceptional dining options for the following travel requirements:
        
        Destination: {travel_data.get('destination')}
        Travel Duration: {travel_data.get('trip_duration')} days
        Number of Travelers: {travel_data.get('travelers')}
        Total Budget: ${travel_data.get('budget')}
        Food Budget: ${food_budget}
        Daily Food Budget: ${daily_food_budget}
        
        Dietary Preferences/Restrictions: {travel_data.get('preferences', {}).get('dietary', 'None specified')}
        Culinary Interests: {travel_data.get('preferences', {}).get('food_interests', 'Open to all cuisines')}
        
        Use the restaurant_search tool and provide comprehensive dining recommendations:
        
        1. **Budget-Friendly Options** (30% of food budget):
           - Authentic street food vendors and markets
           - Local cafes and family-run eateries
           - Food courts and casual dining spots
           - Breakfast and snack options
           - Must-try local specialties under $15
        
        2. **Mid-Range Dining** (50% of food budget):
           - Popular local restaurants with great atmosphere
           - Bistros and casual fine dining
           - Themed restaurants and unique concepts
           - Lunch and dinner options $15-50
           - Regional cuisine specialists
        
        3. **Fine Dining Experiences** (20% of food budget):
           - Michelin-starred or award-winning restaurants
           - Chef's tasting menus and wine pairings
           - Unique culinary experiences and cooking classes
           - Special occasion dining $50+
           - Rooftop or scenic dining locations
        
        For each dining category, provide:
        - Top 3-5 restaurant recommendations with detailed descriptions
        - Signature dishes and must-try specialties
        - Price ranges and average meal costs
        - Best times to visit and reservation requirements
        - Location and accessibility information
        - Atmosphere and dress code expectations
        - Dietary accommodation capabilities
        - Local dining etiquette and customs
        
        4. **Culinary Experiences**:
        - Food tours and market visits
        - Cooking classes and workshops
        - Wine or beer tastings
        - Farm-to-table experiences
        - Cultural dining events
        
        5. **Meal Planning Integration**:
        - Breakfast recommendations near hotels
        - Lunch options near major attractions
        - Dinner suggestions for each evening
        - Snack and coffee break spots
        - Late-night dining options
        
        6. **Local Food Culture Insights**:
        - Traditional meal times and customs
        - Tipping practices and payment methods
        - Seasonal specialties and festivals
        - Food safety considerations
        - Language tips for ordering
        - Local ingredients and cooking methods
        
        7. **Special Considerations**:
        - Vegetarian/vegan options
        - Halal/kosher dining
        - Allergy-friendly restaurants
        - Family-friendly vs romantic settings
        - Group dining accommodations
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive dining recommendations across all price ranges with cultural insights"
        }
    
    def create_meal_schedule(self, dining_options: dict, daily_schedules: dict) -> dict:
        """
        Create optimized meal schedules integrated with daily activities
        """
        prompt = f"""
        Create an optimized meal schedule that integrates with the daily activity itinerary:
        
        Available Dining Options: {dining_options}
        Daily Activity Schedules: {daily_schedules}
        
        Create meal plans that:
        1. **Optimize Location Convenience**:
           - Match restaurants to nearby attractions
           - Minimize travel time for meals
           - Consider transportation between dining and activities
        
        2. **Balance Culinary Experiences**:
           - Mix street food, casual, and fine dining throughout the trip
           - Ensure variety in cuisine types and price ranges
           - Include both tourist favorites and local hidden gems
        
        3. **Consider Practical Timing**:
           - Align meal times with local dining customs
           - Account for attraction opening hours and activity schedules
           - Include adequate time for leisurely meals
           - Plan for early/late dining based on activities
        
        4. **Accommodate Group Needs**:
           - Consider dietary restrictions for all travelers
           - Balance adventurous and familiar food options
           - Include options for different energy levels and appetites
        
        5. **Provide Alternatives**:
           - Backup options for fully booked restaurants
           - Quick meal alternatives for busy sightseeing days
           - Weather-dependent indoor/outdoor dining choices
        
        Format as a detailed meal schedule with specific restaurant recommendations, timing, and integration with daily activities.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Detailed meal schedule integrated with daily activities and practical considerations"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
