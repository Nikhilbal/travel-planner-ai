"""
Dummy API implementations for Travel Planner AI
These provide mock data that can be easily replaced with real API calls
"""

import json
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any

class DummyFlightAPI:
    """Mock flight search API - easily replaceable with Skyscanner API"""
    
    @staticmethod
    def search_flights(origin: str, destination: str, departure_date: str, return_date: str, budget: float) -> Dict[str, Any]:
        # Mock flight data - replace with Skyscanner API call
        airlines = ["Emirates", "Qatar Airways", "Lufthansa", "British Airways", "Air France", "KLM", "Turkish Airlines"]
        budget_airlines = ["Ryanair", "EasyJet", "Southwest", "JetBlue", "Spirit", "Frontier"]
        
        flights = []
        
        # Budget options
        for i in range(2):
            airline = random.choice(budget_airlines)
            price = random.randint(int(budget * 0.15), int(budget * 0.25))
            flights.append({
                "category": "budget",
                "airline": airline,
                "flight_number": f"{airline[:2].upper()}{random.randint(100, 999)}",
                "departure_time": "06:30",
                "arrival_time": "14:45",
                "duration": "8h 15m",
                "layovers": random.randint(1, 2),
                "price": price,
                "pros": ["Affordable", "Direct booking"],
                "cons": ["Early departure", "Basic amenities"]
            })
        
        # Mid-range options
        for i in range(2):
            airline = random.choice(airlines)
            price = random.randint(int(budget * 0.25), int(budget * 0.40))
            flights.append({
                "category": "mid-range",
                "airline": airline,
                "flight_number": f"{airline[:2].upper()}{random.randint(100, 999)}",
                "departure_time": "10:15",
                "arrival_time": "18:30",
                "duration": "7h 15m",
                "layovers": 1,
                "price": price,
                "pros": ["Good timing", "Decent amenities", "Reliable airline"],
                "cons": ["One layover", "Moderate price"]
            })
        
        # Premium options
        for i in range(1):
            airline = random.choice(airlines)
            price = random.randint(int(budget * 0.40), int(budget * 0.60))
            flights.append({
                "category": "premium",
                "airline": airline,
                "flight_number": f"{airline[:2].upper()}{random.randint(100, 999)}",
                "departure_time": "14:20",
                "arrival_time": "22:10",
                "duration": "6h 50m",
                "layovers": 0,
                "price": price,
                "pros": ["Direct flight", "Premium service", "Flexible booking"],
                "cons": ["Higher price"]
            })
        
        return {
            "origin": origin,
            "destination": destination,
            "departure_date": departure_date,
            "return_date": return_date,
            "flights": flights,
            "search_timestamp": datetime.now().isoformat()
        }

class DummyHotelAPI:
    """Mock hotel search API - easily replaceable with Booking.com API"""
    
    @staticmethod
    def search_hotels(destination: str, checkin_date: str, checkout_date: str, budget: float, duration: int) -> Dict[str, Any]:
        # Mock hotel data - replace with Booking.com API call
        budget_hotels = [
            "City Hostel", "Budget Inn", "Traveler's Rest", "Economy Lodge", "Backpacker's Haven"
        ]
        mid_range_hotels = [
            "Grand Plaza Hotel", "City Center Inn", "Business Hotel", "Comfort Suites", "Urban Retreat"
        ]
        luxury_hotels = [
            "The Ritz-Carlton", "Four Seasons", "Marriott", "Hilton", "InterContinental"
        ]
        
        hotels = []
        daily_budget = budget / duration * 0.3  # Assume 30% of budget for accommodation
        
        # Budget hotels
        for hotel_name in budget_hotels[:3]:
            price_per_night = random.randint(int(daily_budget * 0.3), int(daily_budget * 0.6))
            hotels.append({
                "category": "budget",
                "name": hotel_name,
                "star_rating": random.randint(2, 3),
                "location": "City Center",
                "distance_to_center": f"{random.uniform(0.5, 2.0):.1f} km",
                "price_per_night": price_per_night,
                "total_cost": price_per_night * duration,
                "amenities": ["Free WiFi", "24/7 Reception", "Shared Kitchen"],
                "rating": round(random.uniform(7.0, 8.5), 1),
                "pros": ["Great location", "Budget-friendly", "Clean rooms"],
                "cons": ["Basic amenities", "Small rooms"]
            })
        
        # Mid-range hotels
        for hotel_name in mid_range_hotels[:3]:
            price_per_night = random.randint(int(daily_budget * 0.8), int(daily_budget * 1.5))
            hotels.append({
                "category": "mid-range",
                "name": hotel_name,
                "star_rating": random.randint(3, 4),
                "location": "Downtown",
                "distance_to_center": f"{random.uniform(0.2, 1.0):.1f} km",
                "price_per_night": price_per_night,
                "total_cost": price_per_night * duration,
                "amenities": ["Free WiFi", "Breakfast", "Gym", "Room Service"],
                "rating": round(random.uniform(8.0, 9.0), 1),
                "pros": ["Excellent location", "Good amenities", "Professional service"],
                "cons": ["Can be busy", "Moderate price"]
            })
        
        # Luxury hotels
        for hotel_name in luxury_hotels[:2]:
            price_per_night = random.randint(int(daily_budget * 2.0), int(daily_budget * 4.0))
            hotels.append({
                "category": "luxury",
                "name": hotel_name,
                "star_rating": 5,
                "location": "Premium District",
                "distance_to_center": f"{random.uniform(0.1, 0.8):.1f} km",
                "price_per_night": price_per_night,
                "total_cost": price_per_night * duration,
                "amenities": ["Luxury Spa", "Fine Dining", "Concierge", "Valet Parking", "Premium WiFi"],
                "rating": round(random.uniform(9.0, 9.8), 1),
                "pros": ["Luxury experience", "Prime location", "Exceptional service"],
                "cons": ["Premium pricing", "May be formal"]
            })
        
        return {
            "destination": destination,
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "hotels": hotels,
            "search_timestamp": datetime.now().isoformat()
        }

class DummyFoodAPI:
    """Mock food recommendations API - easily replaceable with Google Places API"""
    
    @staticmethod
    def get_food_recommendations(destination: str, budget: float, duration: int) -> Dict[str, Any]:
        # Mock food data - replace with Google Places API call
        daily_food_budget = (budget * 0.25) / duration  # 25% of budget for food
        
        recommendations = {
            "street_food": [
                {
                    "name": "Local Street Market",
                    "cuisine": "Local Street Food",
                    "specialties": ["Grilled skewers", "Fresh fruit", "Local snacks"],
                    "price_range": "$",
                    "average_cost": random.randint(5, 15),
                    "location": "Central Market District",
                    "best_time": "Evening (6-10 PM)",
                    "why_special": "Authentic local flavors at unbeatable prices"
                },
                {
                    "name": "Night Food Stalls",
                    "cuisine": "Traditional",
                    "specialties": ["Noodle soups", "Dumplings", "Grilled meats"],
                    "price_range": "$",
                    "average_cost": random.randint(8, 20),
                    "location": "Old Town Square",
                    "best_time": "Late evening (8 PM - 2 AM)",
                    "why_special": "Late-night local gathering spot with amazing variety"
                }
            ],
            "casual_dining": [
                {
                    "name": "The Local Bistro",
                    "cuisine": "International Fusion",
                    "specialties": ["Signature burgers", "Craft salads", "Local beer"],
                    "price_range": "$$",
                    "average_cost": random.randint(15, 35),
                    "location": "Arts District",
                    "best_time": "Lunch & Dinner",
                    "why_special": "Perfect blend of local and international flavors"
                },
                {
                    "name": "Riverside Café",
                    "cuisine": "Mediterranean",
                    "specialties": ["Fresh seafood", "Pasta", "Wine selection"],
                    "price_range": "$$",
                    "average_cost": random.randint(20, 40),
                    "location": "Waterfront",
                    "best_time": "Sunset dinner",
                    "why_special": "Beautiful views with excellent Mediterranean cuisine"
                }
            ],
            "fine_dining": [
                {
                    "name": "Chef's Table Restaurant",
                    "cuisine": "Contemporary Fine Dining",
                    "specialties": ["Tasting menu", "Wine pairing", "Molecular gastronomy"],
                    "price_range": "$$$",
                    "average_cost": random.randint(80, 150),
                    "location": "Luxury Hotel District",
                    "best_time": "Dinner (reservation required)",
                    "why_special": "Award-winning chef with innovative cuisine"
                }
            ],
            "local_specialties": [
                {
                    "name": "Traditional Family Restaurant",
                    "cuisine": "Regional Traditional",
                    "specialties": ["Heritage recipes", "Family-style portions", "Local wines"],
                    "price_range": "$$",
                    "average_cost": random.randint(25, 50),
                    "location": "Historic Quarter",
                    "best_time": "Dinner",
                    "why_special": "Authentic family recipes passed down generations"
                }
            ]
        }
        
        return {
            "destination": destination,
            "daily_food_budget": daily_food_budget,
            "recommendations": recommendations,
            "search_timestamp": datetime.now().isoformat()
        }

class DummyAttractionsAPI:
    """Mock attractions API - easily replaceable with Google Places API"""
    
    @staticmethod
    def get_attractions(destination: str, budget: float, duration: int) -> Dict[str, Any]:
        # Mock attractions data - replace with Google Places API call
        
        attractions = {
            "must_see": [
                {
                    "name": "Historic City Center",
                    "category": "Historical Site",
                    "description": "UNESCO World Heritage site with stunning architecture",
                    "entry_fee": 0,
                    "opening_hours": "24/7",
                    "time_needed": "2-3 hours",
                    "best_time": "Early morning or late afternoon",
                    "transportation": "Walking distance from city center",
                    "why_visit": "Iconic landmark that defines the city's character"
                },
                {
                    "name": "National Art Museum",
                    "category": "Museum",
                    "description": "World-class collection of local and international art",
                    "entry_fee": random.randint(10, 25),
                    "opening_hours": "9:00 AM - 6:00 PM",
                    "time_needed": "2-4 hours",
                    "best_time": "Weekday mornings",
                    "transportation": "Metro Line 2, Museum Station",
                    "why_visit": "Comprehensive overview of regional art and culture"
                }
            ],
            "hidden_gems": [
                {
                    "name": "Secret Garden Café",
                    "category": "Local Favorite",
                    "description": "Hidden courtyard café known only to locals",
                    "entry_fee": 0,
                    "opening_hours": "8:00 AM - 8:00 PM",
                    "time_needed": "1-2 hours",
                    "best_time": "Afternoon coffee break",
                    "transportation": "Hidden alley behind main square",
                    "why_visit": "Authentic local atmosphere away from tourist crowds"
                },
                {
                    "name": "Sunset Viewpoint",
                    "category": "Natural Beauty",
                    "description": "Panoramic city views especially beautiful at sunset",
                    "entry_fee": 0,
                    "opening_hours": "24/7",
                    "time_needed": "1 hour",
                    "best_time": "30 minutes before sunset",
                    "transportation": "15-minute uphill walk or taxi",
                    "why_visit": "Best Instagram spots with breathtaking views"
                }
            ],
            "activities": [
                {
                    "name": "River Cruise",
                    "category": "Sightseeing",
                    "description": "Scenic boat tour along the historic river",
                    "entry_fee": random.randint(20, 40),
                    "opening_hours": "10:00 AM - 8:00 PM",
                    "time_needed": "1.5 hours",
                    "best_time": "Evening cruise for city lights",
                    "transportation": "River pier near central bridge",
                    "why_visit": "Unique perspective of the city from the water"
                },
                {
                    "name": "Local Cooking Class",
                    "category": "Cultural Experience",
                    "description": "Learn to cook traditional dishes with local chef",
                    "entry_fee": random.randint(50, 80),
                    "opening_hours": "By appointment",
                    "time_needed": "3 hours",
                    "best_time": "Morning or afternoon",
                    "transportation": "Cooking studio in residential area",
                    "why_visit": "Hands-on cultural immersion with take-home skills"
                }
            ],
            "free_activities": [
                {
                    "name": "Public Park Walking Tour",
                    "category": "Nature",
                    "description": "Self-guided tour through the city's largest park",
                    "entry_fee": 0,
                    "opening_hours": "6:00 AM - 10:00 PM",
                    "time_needed": "1-3 hours",
                    "best_time": "Early morning or evening",
                    "transportation": "Central Park entrance",
                    "why_visit": "Free exercise and nature in the city center"
                },
                {
                    "name": "Weekly Local Market",
                    "category": "Cultural",
                    "description": "Traditional market with local produce and crafts",
                    "entry_fee": 0,
                    "opening_hours": "Saturday 7:00 AM - 2:00 PM",
                    "time_needed": "1-2 hours",
                    "best_time": "Morning for best selection",
                    "transportation": "Market Square",
                    "why_visit": "Authentic local culture and great photo opportunities"
                }
            ]
        }
        
        return {
            "destination": destination,
            "attractions": attractions,
            "search_timestamp": datetime.now().isoformat()
        }

# Utility functions for easy API replacement
def replace_with_real_apis():
    """
    Instructions for replacing dummy APIs with real ones:
    
    1. Skyscanner API for flights:
       - Replace DummyFlightAPI.search_flights() with Skyscanner API calls
       - Use RapidAPI Skyscanner endpoint
       - Maintain the same return structure
    
    2. Booking.com API for hotels:
       - Replace DummyHotelAPI.search_hotels() with Booking.com API
       - Use Booking.com Partner API or RapidAPI
       - Keep the same JSON structure
    
    3. Google Places API for food and attractions:
       - Replace DummyFoodAPI and DummyAttractionsAPI
       - Use Google Places API with appropriate place types
       - Filter by ratings and reviews
    """
    pass

# Error handling wrapper
def api_call_with_fallback(api_function, *args, **kwargs):
    """
    Wrapper function that calls real API and falls back to dummy data on failure
    """
    try:
        # Try real API call first
        return api_function(*args, **kwargs)
    except Exception as e:
        print(f"API call failed: {e}. Using dummy data as fallback.")
        # Return dummy data as fallback
        if api_function.__name__ == 'search_flights':
            return DummyFlightAPI.search_flights(*args, **kwargs)
        elif api_function.__name__ == 'search_hotels':
            return DummyHotelAPI.search_hotels(*args, **kwargs)
        elif api_function.__name__ == 'get_food_recommendations':
            return DummyFoodAPI.get_food_recommendations(*args, **kwargs)
        elif api_function.__name__ == 'get_attractions':
            return DummyAttractionsAPI.get_attractions(*args, **kwargs)
        else:
            raise e
