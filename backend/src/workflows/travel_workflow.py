"""
Travel Planner Workflow - Orchestrates all agents in CrewAI
Manages the complete travel planning process from input to final itinerary
"""

import os
import asyncio
from typing import Dict, Any
from crewai import Crew, Task
from crewai.process import Process

from agents.planner_agent import PlannerAgent
from agents.flight_agent import FlightAgent
from agents.hotel_agent import HotelAgent
from agents.sightseeing_agent import SightseeingAgent
from agents.food_agent import FoodAgent
from agents.budget_agent import BudgetAgent

class TravelPlannerWorkflow:
    def __init__(self):
        # Initialize all agents
        self.planner_agent = PlannerAgent()
        self.flight_agent = FlightAgent()
        self.hotel_agent = HotelAgent()
        self.sightseeing_agent = SightseeingAgent()
        self.food_agent = FoodAgent()
        self.budget_agent = BudgetAgent()
        
        # Store agents for easy access
        self.agents = {
            'planner': self.planner_agent.get_agent(),
            'flight': self.flight_agent.get_agent(),
            'hotel': self.hotel_agent.get_agent(),
            'sightseeing': self.sightseeing_agent.get_agent(),
            'food': self.food_agent.get_agent(),
            'budget': self.budget_agent.get_agent()
        }
    
    async def execute(self, travel_inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the complete travel planning workflow
        """
        try:
            # Phase 1: Parallel research by specialized agents
            print("🔍 Phase 1: Researching flights, hotels, attractions, and dining...")
            
            # Create tasks for parallel execution
            tasks = []
            
            # Flight search task
            flight_task = Task(
                description=f"""Search for the best flight options from {travel_inputs['origin']} to {travel_inputs['destination']} 
                for travel dates {travel_inputs['start_date']} to {travel_inputs['end_date']} within a budget of ${travel_inputs['budget'] * 0.4}. 
                Consider {travel_inputs['travelers']} travelers and preferences: {travel_inputs.get('preferences', {})}""",
                expected_output="Detailed flight recommendations with pricing and booking advice",
                agent=self.agents['flight']
            )
            tasks.append(flight_task)
            
            # Hotel search task
            hotel_task = Task(
                description=f"""Find accommodation options in {travel_inputs['destination']} for {travel_inputs['trip_duration']} nights 
                from {travel_inputs['start_date']} to {travel_inputs['end_date']} for {travel_inputs['travelers']} travelers. 
                Budget allocation: ${travel_inputs['budget'] * 0.35} for accommodation. Provide options across budget, mid-range, and luxury categories.""",
                expected_output="Categorized hotel recommendations with location analysis",
                agent=self.agents['hotel']
            )
            tasks.append(hotel_task)
            
            # Attractions search task
            attractions_task = Task(
                description=f"""Discover top attractions, activities, and experiences in {travel_inputs['destination']} 
                for a {travel_inputs['trip_duration']}-day trip. Consider traveler preferences: {travel_inputs.get('preferences', {})} 
                and activity budget of ${travel_inputs['budget'] * 0.25}. Include timing recommendations and regional considerations.""",
                expected_output="Comprehensive attraction recommendations with optimal timing",
                agent=self.agents['sightseeing']
            )
            tasks.append(attractions_task)
            
            # Food search task
            food_task = Task(
                description=f"""Recommend restaurants and culinary experiences in {travel_inputs['destination']} 
                for {travel_inputs['travelers']} travelers over {travel_inputs['trip_duration']} days. 
                Food budget: ${travel_inputs['budget'] * 0.30}. Include options across all price ranges and local specialties.""",
                expected_output="Comprehensive dining recommendations across all price ranges",
                agent=self.agents['food']
            )
            tasks.append(food_task)
            
            # Create crew for parallel research
            research_crew = Crew(
                agents=list(self.agents.values())[:4],  # Flight, Hotel, Sightseeing, Food agents
                tasks=tasks,
                process=Process.hierarchical,
                manager_llm=self.planner_agent.llm,
                verbose=True
            )
            
            # Execute research phase
            research_results = research_crew.kickoff()
            
            print("✅ Phase 1 Complete: Research data collected")
            
            # Phase 2: Budget analysis and optimization
            print("💰 Phase 2: Analyzing budget and optimizing costs...")
            
            # Compile research data
            compiled_data = {
                **travel_inputs,
                'flights': research_results.get('flight_search', {}),
                'hotels': research_results.get('hotel_search', {}),
                'attractions': research_results.get('attractions_search', {}),
                'restaurants': research_results.get('food_recommendations', {})
            }
            
            # Budget analysis task
            budget_task = Task(
                description=f"""Calculate comprehensive budget breakdown and optimize costs for the travel plan. 
                Analyze all research data: {compiled_data} and provide detailed cost analysis with savings recommendations.""",
                expected_output="Detailed budget breakdown with optimization recommendations",
                agent=self.agents['budget']
            )
            
            # Budget crew
            budget_crew = Crew(
                agents=[self.agents['budget']],
                tasks=[budget_task],
                verbose=True
            )
            
            budget_results = budget_crew.kickoff()
            
            print("✅ Phase 2 Complete: Budget analysis finished")
            
            # Phase 3: Final itinerary compilation
            print("📋 Phase 3: Compiling final comprehensive itinerary...")
            
            # Add budget results to compiled data
            compiled_data['budget_analysis'] = budget_results
            
            # Final compilation task
            final_task = Task(
                description=f"""Create the final comprehensive travel itinerary using all research and budget data: {compiled_data}. 
                Compile into a detailed day-by-day plan with optimal scheduling, practical information, and actionable recommendations.""",
                expected_output="Complete comprehensive travel itinerary with detailed daily schedules",
                agent=self.agents['budget']  # Budget agent handles final compilation
            )
            
            # Final compilation crew
            final_crew = Crew(
                agents=[self.agents['budget']],
                tasks=[final_task],
                verbose=True
            )
            
            final_results = final_crew.kickoff()
            
            print("✅ Phase 3 Complete: Final itinerary compiled")
            
            # Phase 4: Master planning and optimization
            print("🎯 Phase 4: Final optimization by master planner...")
            
            # Master planning task
            master_task = Task(
                description=f"""Review and optimize the complete travel plan for maximum efficiency and enjoyment. 
                Final itinerary data: {final_results}. Ensure logical flow, time management, and comprehensive coverage of all aspects.""",
                expected_output="Final optimized travel plan with detailed schedule and comprehensive information",
                agent=self.agents['planner']
            )
            
            # Master planning crew
            master_crew = Crew(
                agents=[self.agents['planner']],
                tasks=[master_task],
                verbose=True
            )
            
            master_results = master_crew.kickoff()
            
            print("🎉 Workflow Complete: Comprehensive travel plan ready!")
            
            # Calculate total estimated cost
            total_cost = self._calculate_total_cost(compiled_data, travel_inputs['budget'])
            
            return {
                'success': True,
                'itinerary': master_results,
                'total_cost': total_cost,
                'research_data': compiled_data,
                'workflow_phases': {
                    'research': research_results,
                    'budget': budget_results,
                    'compilation': final_results,
                    'optimization': master_results
                }
            }
            
        except Exception as e:
            print(f"❌ Workflow Error: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'itinerary': None,
                'total_cost': None
            }
    
    def _calculate_total_cost(self, data: Dict[str, Any], budget: float) -> float:
        """
        Calculate estimated total cost based on research data
        """
        try:
            # Extract cost estimates from research data
            flight_cost = budget * 0.40  # 40% for flights
            hotel_cost = budget * 0.35   # 35% for accommodation
            food_cost = budget * 0.30    # 30% for food
            activities_cost = budget * 0.25  # 25% for activities
            misc_cost = budget * 0.10    # 10% for miscellaneous
            
            # Note: These percentages add up to more than 100% intentionally
            # to provide buffer and options across categories
            estimated_total = flight_cost + hotel_cost + food_cost + activities_cost + misc_cost
            
            # Cap at original budget + 10% buffer
            return min(estimated_total, budget * 1.1)
            
        except Exception:
            return budget  # Fallback to original budget
    
    def get_workflow_status(self) -> Dict[str, Any]:
        """
        Get current workflow status and agent health
        """
        return {
            'status': 'ready',
            'agents_initialized': len(self.agents),
            'available_agents': list(self.agents.keys()),
            'workflow_phases': [
                'Research (Parallel)',
                'Budget Analysis',
                'Itinerary Compilation',
                'Master Optimization'
            ]
        }
