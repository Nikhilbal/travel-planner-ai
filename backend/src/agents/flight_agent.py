"""
Flight Agent - Specialized in finding and comparing flight options
Integrates with flight APIs and provides detailed flight recommendations
"""

import os
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools.api_tools import FlightSearchTool

class FlightAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.3
        )
        
        self.flight_search_tool = FlightSearchTool()
        
        self.agent = Agent(
            role="Flight Search Specialist",
            goal="Find the best flight options that balance cost, convenience, and travel preferences within the specified budget",
            backstory="""You are a flight booking expert with extensive knowledge of airline routes, 
            pricing patterns, and booking strategies. You have access to multiple flight search engines 
            and understand how to find the best deals while considering factors like layovers, baggage 
            policies, airline reliability, and passenger comfort. You excel at matching travelers with 
            flights that best suit their needs and budget.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            tools=[self.flight_search_tool],
            max_iter=2
        )
    
    def search_flights(self, travel_data: dict) -> dict:
        """
        Search for flight options based on travel requirements
        """
        prompt = f"""
        Search for the best flight options for the following travel requirements:
        
        Origin: {travel_data.get('origin')}
        Destination: {travel_data.get('destination')}
        Departure Date: {travel_data.get('start_date')}
        Return Date: {travel_data.get('end_date')}
        Number of Travelers: {travel_data.get('travelers')}
        Total Budget: ${travel_data.get('budget')}
        Flight Budget (estimated 40% of total): ${travel_data.get('budget', 0) * 0.4}
        
        Preferences: {travel_data.get('preferences', {})}
        
        Use the flight_search tool to find available options and then provide:
        1. Top 3 recommended flights with detailed comparison
        2. Budget vs Premium options analysis
        3. Pros and cons of each option
        4. Best value recommendation with justification
        5. Alternative dates if current dates are expensive
        6. Tips for potential savings
        
        Consider factors like:
        - Total travel time including layovers
        - Baggage allowances
        - Airline reputation and reliability
        - Departure/arrival times convenience
        - Refund and change policies
        - Seat selection options
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Detailed flight recommendations with analysis and booking advice"
        }
    
    def analyze_flight_deals(self, flight_options: list) -> dict:
        """
        Analyze flight deals and provide recommendations
        """
        prompt = f"""
        Analyze the following flight options and provide detailed recommendations:
        
        Flight Options: {flight_options}
        
        Provide analysis including:
        1. Best overall value flight with reasoning
        2. Most convenient flight option
        3. Budget-friendly option
        4. Potential hidden costs to watch for
        5. Booking timing recommendations
        6. Alternative routing suggestions if applicable
        
        Format as a structured recommendation with clear pros/cons for each option.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive flight analysis with clear recommendations"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
