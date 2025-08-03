"""
Budget Agent - Specialized in financial planning and cost optimization for travel
Calculates detailed budget breakdowns and compiles final comprehensive itineraries
"""

import os
from crewai import Agent
from langchain_openai import ChatOpenAI

class BudgetAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=os.getenv("OPENAI_MODEL", "gpt-4o"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.2
        )
        
        self.agent = Agent(
            role="Budget Analyst and Itinerary Compiler",
            goal="Calculate comprehensive travel costs, optimize budget allocation, and compile the final detailed travel plan",
            backstory="""You are a meticulous financial planner specialized in travel budgeting with over 10 years 
            of experience in cost optimization and itinerary compilation. You excel at breaking down complex travel 
            expenses, identifying potential cost savings, and creating detailed budget forecasts. You understand 
            hidden costs, seasonal price variations, and how to maximize value while staying within budget constraints. 
            You also specialize in compiling all travel research into coherent, actionable itineraries.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
            max_iter=2
        )
    
    def calculate_comprehensive_budget(self, travel_data: dict) -> dict:
        """
        Calculate detailed budget breakdown for the entire trip
        """
        prompt = f"""
        Calculate a comprehensive budget breakdown for the following travel plan:
        
        Travel Details:
        - Destination: {travel_data.get('destination')}
        - Duration: {travel_data.get('trip_duration')} days
        - Travelers: {travel_data.get('travelers')}
        - Total Budget: ${travel_data.get('budget')}
        
        Available Options:
        - Flights: {travel_data.get('flights', 'Not available')}
        - Hotels: {travel_data.get('hotels', 'Not available')}
        - Attractions: {travel_data.get('attractions', 'Not available')}
        - Restaurants: {travel_data.get('restaurants', 'Not available')}
        
        Create a detailed budget analysis including:
        
        1. **Primary Expense Categories**:
           - Flights: 35-45% of budget
           - Accommodation: 25-35% of budget
           - Food & Dining: 20-30% of budget
           - Activities & Attractions: 15-25% of budget
           - Transportation (local): 5-10% of budget
           - Miscellaneous/Shopping: 5-15% of budget
        
        2. **Detailed Cost Breakdown**:
           - Per person costs for each category
           - Daily average spending
           - Fixed costs vs variable costs
           - Mandatory vs optional expenses
        
        3. **Budget Optimization Recommendations**:
           - Areas where money can be saved
           - Value-for-money alternatives
           - Splurge vs save recommendations
           - Seasonal pricing considerations
        
        4. **Hidden Costs & Contingencies**:
           - Visa fees, travel insurance
           - Airport transfers and local transportation
           - Tipping customs and service charges
           - Emergency fund recommendations (10-15% of budget)
           - Currency exchange considerations
        
        5. **Cost Comparison Analysis**:
           - Budget vs mid-range vs luxury options
           - Cost per day breakdown
           - Value assessment for each expense category
        
        6. **Money-Saving Tips**:
           - Booking strategies and timing
           - Free activities and attractions
           - Local transportation hacks
           - Dining cost optimization
           - Group discounts and package deals
        
        7. **Payment and Financial Logistics**:
           - Best payment methods for the destination
           - ATM availability and fees
           - Credit card acceptance
           - Cash requirements
           - Currency exchange recommendations
        
        Provide specific dollar amounts and percentages for each category with clear justifications.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Comprehensive budget breakdown with optimization recommendations and financial logistics"
        }
    
    def compile_final_itinerary(self, all_travel_data: dict) -> dict:
        """
        Compile all research into a comprehensive final travel itinerary
        """
        prompt = f"""
        Compile all travel research into a comprehensive, actionable final itinerary:
        
        Complete Travel Data: {all_travel_data}
        
        Create a master travel document that includes:
        
        1. **Executive Summary**:
           - Trip overview and highlights
           - Total cost breakdown
           - Key recommendations and must-dos
           - Important dates and deadlines
        
        2. **Pre-Trip Preparation**:
           - Booking checklist with deadlines
           - Required documents (passport, visa, etc.)
           - Packing recommendations
           - Health and safety preparations
           - Travel insurance recommendations
           - Currency and payment setup
        
        3. **Day-by-Day Detailed Itinerary**:
           For each day, provide:
           - Morning schedule with specific times
           - Afternoon activities and locations
           - Evening plans and dining
           - Transportation between locations
           - Estimated costs for the day
           - Weather considerations
           - Backup plans for rain/closures
           - Local tips and cultural notes
        
        4. **Accommodation Details**:
           - Hotel recommendations with booking links
           - Check-in/check-out procedures
           - Amenities and services available
           - Local area information
           - Transportation to/from hotel
        
        5. **Transportation Guide**:
           - Flight details and airport information
           - Local transportation options
           - Walking routes and distances
           - Public transit guides
           - Taxi/rideshare information
           - Parking considerations if applicable
        
        6. **Dining Schedule**:
           - Restaurant reservations needed
           - Meal recommendations by location
           - Local food specialties to try
           - Dietary restriction accommodations
           - Tipping and payment customs
        
        7. **Attractions & Activities**:
           - Ticket booking requirements
           - Opening hours and best visiting times
           - Photography policies
           - Accessibility information
           - Group discounts available
        
        8. **Emergency Information**:
           - Local emergency contacts
           - Embassy/consulate information
           - Hospital and pharmacy locations
           - Travel insurance claim procedures
           - Lost document procedures
        
        9. **Cultural Guidelines**:
           - Local customs and etiquette
           - Dress codes for different venues
           - Language basics and useful phrases
           - Tipping practices
           - Business hours and local holidays
        
        10. **Final Checklist**:
            - 30 days before departure
            - 1 week before departure
            - Day of departure
            - Upon arrival checklist
        
        Format as a comprehensive, printable travel guide with clear sections and actionable information.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Complete comprehensive travel itinerary with all practical details and actionable information"
        }
    
    def optimize_value_and_savings(self, budget_data: dict, preferences: dict) -> dict:
        """
        Provide specific recommendations for maximizing value and finding savings
        """
        prompt = f"""
        Analyze the budget and provide specific value optimization recommendations:
        
        Budget Data: {budget_data}
        Traveler Preferences: {preferences}
        
        Provide actionable advice for:
        1. **Immediate Cost Savings**:
           - Alternative booking strategies
           - Timing optimizations
           - Package deal opportunities
           - Group discount possibilities
        
        2. **Value Maximization**:
           - Best bang-for-buck activities
           - Free alternatives to paid attractions
           - Local experiences vs tourist traps
           - Quality vs cost trade-offs
        
        3. **Flexible Budget Allocation**:
           - Where to splurge for maximum impact
           - Where to save without sacrificing experience
           - Contingency fund recommendations
           - Last-minute adjustment strategies
        
        Include specific dollar amounts and percentage savings where possible.
        """
        
        return {
            "agent": self.agent,
            "prompt": prompt,
            "expected_output": "Specific value optimization recommendations with actionable cost-saving strategies"
        }
    
    def get_agent(self):
        """Return the CrewAI agent instance"""
        return self.agent
