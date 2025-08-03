"""
API Integration Tools for Travel Planner
Handles external API calls for flights, hotels, attractions, and other services
"""

import os
import json
import aiohttp
import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime, date
import requests
from crewai_tools import BaseTool

class FlightSearchTool(BaseTool):
    name: str = "flight_search"
    description: str = "Search for flights using Skyscanner API or fallback to mock data"
    
    def _run(self, origin: str, destination: str, departure_date: str, return_date: str = None, budget: float = None) -> str:
        """Search for flights between origin and destination"""
        try:
            # For now, using mock data - replace with actual Skyscanner API
            mock_flights = self._get_mock_flights(origin, destination, departure_date, return_date, budget)
            return json.dumps(mock_flights, indent=2)
        except Exception as e:
            return f"Error searching flights: {str(e)}"
    
    def _get_mock_flights(self, origin: str, destination: str, departure_date: str, return_date: str = None, budget: float = None) -> List[Dict]:
        """Generate realistic mock flight data"""
        base_price = 300 if budget and budget > 1000 else 150
        
        flights = [
            {
                "airline": "Emirates",
                "flight_number": "EK123",
                "departure_time": "08:30",
                "arrival_time": "14:45",
                "duration": "6h 15m",
                "price": base_price + 200,
                "stops": 0,
                "class": "Economy",
                "baggage": "23kg included"
            },
            {
                "airline": "Lufthansa",
                "flight_number": "LH456",
                "departure_time": "11:20",
                "arrival_time": "18:30",
                "duration": "7h 10m",
                "price": base_price + 50,
                "stops": 1,
                "class": "Economy",
                "baggage": "23kg included"
            },
            {
                "airline": "Qatar Airways",
                "flight_number": "QR789",
                "departure_time": "15:45",
                "arrival_time": "22:15",
                "duration": "6h 30m",
                "price": base_price + 150,
                "stops": 0,
                "class": "Economy",
                "baggage": "30kg included"
            }
        ]
        
        if return_date:
            for flight in flights:
                flight["return_flight"] = {
                    "departure_time": "10:30",
                    "arrival_time": "16:45",
                    "duration": flight["duration"],
                    "price_included": True
                }
        
        return flights

class HotelSearchTool(BaseTool):
    name: str = "hotel_search"
    description: str = "Search for hotels using Booking.com API or fallback to mock data"
    
    def _run(self, destination: str, check_in: str, check_out: str, budget_category: str = "all") -> str:
        """Search for hotels in destination"""
        try:
            mock_hotels = self._get_mock_hotels(destination, check_in, check_out, budget_category)
            return json.dumps(mock_hotels, indent=2)
        except Exception as e:
            return f"Error searching hotels: {str(e)}"
    
    def _get_mock_hotels(self, destination: str, check_in: str, check_out: str, budget_category: str) -> Dict[str, List[Dict]]:
        """Generate realistic mock hotel data categorized by budget"""
        
        hotels = {
            "budget": [
                {
                    "name": f"Budget Inn {destination}",
                    "rating": 3.2,
                    "price_per_night": 45,
                    "amenities": ["Free WiFi", "24/7 Reception", "Air Conditioning"],
                    "location": "City Center - 2km",
                    "reviews": 1250,
                    "breakfast_included": False
                },
                {
                    "name": f"Backpacker Hostel {destination}",
                    "rating": 3.8,
                    "price_per_night": 25,
                    "amenities": ["Free WiFi", "Shared Kitchen", "Laundry"],
                    "location": "Downtown - 1.5km",
                    "reviews": 890,
                    "breakfast_included": True
                }
            ],
            "mid_range": [
                {
                    "name": f"Grand Hotel {destination}",
                    "rating": 4.2,
                    "price_per_night": 120,
                    "amenities": ["Free WiFi", "Gym", "Restaurant", "Room Service"],
                    "location": "City Center - 0.5km",
                    "reviews": 2340,
                    "breakfast_included": True
                },
                {
                    "name": f"Business Hotel {destination}",
                    "rating": 4.0,
                    "price_per_night": 95,
                    "amenities": ["Free WiFi", "Business Center", "Airport Shuttle"],
                    "location": "Business District - 3km",
                    "reviews": 1890,
                    "breakfast_included": False
                }
            ],
            "luxury": [
                {
                    "name": f"Luxury Resort {destination}",
                    "rating": 4.8,
                    "price_per_night": 350,
                    "amenities": ["Spa", "Pool", "Fine Dining", "Concierge", "Valet Parking"],
                    "location": "Premium Location - 0.2km",
                    "reviews": 3450,
                    "breakfast_included": True
                },
                {
                    "name": f"Five Star Hotel {destination}",
                    "rating": 4.6,
                    "price_per_night": 280,
                    "amenities": ["Spa", "Multiple Restaurants", "Butler Service", "Pool"],
                    "location": "Historic District - 0.8km",
                    "reviews": 2890,
                    "breakfast_included": True
                }
            ]
        }
        
        if budget_category != "all":
            return {budget_category: hotels.get(budget_category, [])}
        
        return hotels

class AttractionsSearchTool(BaseTool):
    name: str = "attractions_search"
    description: str = "Search for attractions and activities using Google Places API or fallback to mock data"
    
    def _run(self, destination: str, interests: List[str] = None) -> str:
        """Search for attractions in destination"""
        try:
            mock_attractions = self._get_mock_attractions(destination, interests)
            return json.dumps(mock_attractions, indent=2)
        except Exception as e:
            return f"Error searching attractions: {str(e)}"
    
    def _get_mock_attractions(self, destination: str, interests: List[str] = None) -> List[Dict]:
        """Generate realistic mock attraction data"""
        
        attractions = [
            {
                "name": f"Historic {destination} Cathedral",
                "category": "Historical",
                "rating": 4.6,
                "description": "Beautiful historic cathedral with stunning architecture",
                "best_time_to_visit": "Morning (9-11 AM)",
                "duration": "1-2 hours",
                "entry_fee": 15,
                "location": "City Center",
                "coordinates": {"lat": 40.7128, "lng": -74.0060}
            },
            {
                "name": f"{destination} Art Museum",
                "category": "Museum",
                "rating": 4.4,
                "description": "World-class art collection spanning centuries",
                "best_time_to_visit": "Afternoon (2-5 PM)",
                "duration": "2-3 hours",
                "entry_fee": 25,
                "location": "Arts District",
                "coordinates": {"lat": 40.7614, "lng": -73.9776}
            },
            {
                "name": f"Central {destination} Park",
                "category": "Nature",
                "rating": 4.5,
                "description": "Large urban park perfect for walking and relaxation",
                "best_time_to_visit": "Early Morning (7-9 AM) or Evening (5-7 PM)",
                "duration": "2-4 hours",
                "entry_fee": 0,
                "location": "City Center",
                "coordinates": {"lat": 40.7829, "lng": -73.9654}
            },
            {
                "name": f"{destination} Market Square",
                "category": "Shopping",
                "rating": 4.3,
                "description": "Vibrant local market with crafts, food, and souvenirs",
                "best_time_to_visit": "Morning (10 AM-12 PM)",
                "duration": "1-2 hours",
                "entry_fee": 0,
                "location": "Old Town",
                "coordinates": {"lat": 40.7505, "lng": -73.9934}
            },
            {
                "name": f"{destination} Observation Deck",
                "category": "Viewpoint",
                "rating": 4.7,
                "description": "Panoramic city views from the highest point",
                "best_time_to_visit": "Sunset (6-8 PM)",
                "duration": "1 hour",
                "entry_fee": 30,
                "location": "Downtown",
                "coordinates": {"lat": 40.7484, "lng": -73.9857}
            }
        ]
        
        return attractions

class RestaurantSearchTool(BaseTool):
    name: str = "restaurant_search"
    description: str = "Search for restaurants and food experiences"
    
    def _run(self, destination: str, cuisine_type: str = "all", budget_range: str = "all") -> str:
        """Search for restaurants in destination"""
        try:
            mock_restaurants = self._get_mock_restaurants(destination, cuisine_type, budget_range)
            return json.dumps(mock_restaurants, indent=2)
        except Exception as e:
            return f"Error searching restaurants: {str(e)}"
    
    def _get_mock_restaurants(self, destination: str, cuisine_type: str, budget_range: str) -> Dict[str, List[Dict]]:
        """Generate realistic mock restaurant data"""
        
        restaurants = {
            "budget": [
                {
                    "name": f"Local Street Food {destination}",
                    "cuisine": "Local",
                    "rating": 4.2,
                    "price_range": "$",
                    "average_cost": 8,
                    "specialties": ["Street Tacos", "Local Soup", "Fresh Juice"],
                    "best_time": "Lunch (12-2 PM)",
                    "location": "Street Market"
                },
                {
                    "name": f"Family Diner {destination}",
                    "cuisine": "International",
                    "rating": 3.9,
                    "price_range": "$",
                    "average_cost": 12,
                    "specialties": ["Burgers", "Pasta", "Local Beer"],
                    "best_time": "Dinner (6-8 PM)",
                    "location": "City Center"
                }
            ],
            "mid_range": [
                {
                    "name": f"Bistro {destination}",
                    "cuisine": "European",
                    "rating": 4.4,
                    "price_range": "$$",
                    "average_cost": 35,
                    "specialties": ["Wine Selection", "Seasonal Menu", "Artisan Bread"],
                    "best_time": "Dinner (7-9 PM)",
                    "location": "Historic Quarter"
                },
                {
                    "name": f"Fusion Kitchen {destination}",
                    "cuisine": "Fusion",
                    "rating": 4.3,
                    "price_range": "$$",
                    "average_cost": 28,
                    "specialties": ["Creative Cocktails", "Fusion Dishes", "Dessert Tasting"],
                    "best_time": "Dinner (6:30-8:30 PM)",
                    "location": "Trendy District"
                }
            ],
            "fine_dining": [
                {
                    "name": f"Michelin Star {destination}",
                    "cuisine": "Fine Dining",
                    "rating": 4.8,
                    "price_range": "$$$",
                    "average_cost": 120,
                    "specialties": ["Tasting Menu", "Wine Pairing", "Chef's Special"],
                    "best_time": "Dinner (8-10 PM)",
                    "location": "Upscale District",
                    "reservation_required": True
                }
            ]
        }
        
        if budget_range != "all":
            return {budget_range: restaurants.get(budget_range, [])}
        
        return restaurants
