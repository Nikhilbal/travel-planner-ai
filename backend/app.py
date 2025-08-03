#!/usr/bin/env python3
"""
Travel Planner AI - Minimal Working Backend
Simple HTTP server with CORS support
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
from datetime import datetime
import random
import os

# Try to import optional dependencies
try:
    from pdf_generator import generate_itinerary_pdf, create_pdf_download_response
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("⚠️  PDF generation not available. Install reportlab: pip install reportlab")

try:
    from communication import send_email_itinerary, send_whatsapp_itinerary, get_shareable_link
    COMMUNICATION_AVAILABLE = True
except ImportError:
    COMMUNICATION_AVAILABLE = False
    print("⚠️  Email/WhatsApp features not available. Install requests: pip install requests")

# Mock data for demonstration
def generate_mock_itinerary(destination, origin, start_date, end_date, budget, duration):
    return f"""
🌍 TRAVEL PLANNER AI - YOUR PERSONALIZED ITINERARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 DESTINATION: {destination}
🛫 DEPARTURE: {origin}
📅 DATES: {start_date} to {end_date} ({duration} days)
💰 BUDGET: ${budget:,}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✈️ FLIGHT RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET OPTION:
   • Emirates EK{random.randint(100, 999)}
   • Departure: 06:30 | Arrival: 14:45
   • Duration: 8h 15m | Layovers: 1
   • Price: ${random.randint(int(budget * 0.15), int(budget * 0.25))}

💎 PREMIUM OPTION:
   • Qatar Airways QR{random.randint(100, 999)}
   • Departure: 14:20 | Arrival: 22:10
   • Duration: 6h 50m | Direct flight
   • Price: ${random.randint(int(budget * 0.40), int(budget * 0.60))}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏨 ACCOMMODATION RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET CHOICE:
   • City Hostel (3⭐)
   • Location: City Center (1.2 km from center)
   • Price: ${random.randint(50, 80)}/night | Total: ${random.randint(50, 80) * duration}
   • Rating: 8.2/10

🌟 MID-RANGE CHOICE:
   • Grand Plaza Hotel (4⭐)
   • Location: Downtown (0.5 km from center)
   • Price: ${random.randint(120, 180)}/night | Total: ${random.randint(120, 180) * duration}
   • Rating: 8.8/10

💎 LUXURY CHOICE:
   • The Ritz-Carlton (5⭐)
   • Location: Premium District (0.3 km from center)
   • Price: ${random.randint(300, 500)}/night | Total: ${random.randint(300, 500) * duration}
   • Rating: 9.5/10

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 DAY-BY-DAY ITINERARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌅 DAY 1: ARRIVAL & EXPLORATION
   🌅 Morning (9:00-12:00): Arrive and check into hotel
      • Get oriented with the city center
      • Visit Tourist Information Center
   
   🍴 Lunch (12:00-14:00): Local Bistro
      • Cuisine: International Fusion
      • Specialty: Signature burgers and craft salads
      • Cost: ~$25
   
   🌞 Afternoon (14:00-18:00): Historic City Center
      • UNESCO World Heritage site with stunning architecture
      • Time needed: 2-3 hours
      • Entry fee: FREE
   
   🍽️ Dinner (19:00-21:00): Night Food Stalls
      • Experience: Late-night local gathering spot
      • Cost: ~$15
   
   🌆 Evening (21:00+): Explore Secret Garden Café
      • Hidden courtyard café known only to locals

🌅 DAY 2: CULTURE & CUISINE
   🌅 Morning (9:00-12:00): National Art Museum
      • World-class collection of local and international art
      • Best time: Weekday mornings
      • Entry fee: $20
   
   🍴 Lunch (12:00-14:00): Traditional Family Restaurant
      • Cuisine: Regional Traditional
      • Why special: Authentic family recipes passed down generations
      • Cost: ~$35
   
   🌞 Afternoon (14:00-18:00): River Cruise
      • Scenic boat tour along the historic river
      • Duration: 1.5 hours
      • Cost: $30
   
   🍽️ Dinner (19:00-21:00): Riverside Café
      • Cuisine: Mediterranean
      • Location: Waterfront with beautiful views
      • Cost: ~$40
   
   🌆 Evening (21:00+): Relax at Sunset Viewpoint
      • Panoramic city views especially beautiful at sunset

🌅 DAY 3: ADVENTURE & DISCOVERY
   🌅 Morning (9:00-12:00): Public Park Walking Tour
      • Self-guided tour through the city's largest park
      • Best time: Early morning
      • Cost: FREE!
   
   🍴 Lunch (12:00-14:00): Local Street Market
      • Specialties: Grilled skewers, fresh fruit, local snacks
      • Best time: Afternoon
      • Cost: ~$12
   
   🌞 Afternoon (14:00-18:00): Local Cooking Class
      • Learn to cook traditional dishes with local chef
      • Duration: 3 hours
      • Cost: $65
   
   🍽️ Dinner (19:00-21:00): Chef's Table Restaurant
      • Cuisine: Contemporary Fine Dining
      • Why special: Award-winning chef with innovative cuisine
      • Cost: ~$120 (splurge!)
   
   🌆 Evening (21:00+): Free time for shopping or relaxation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 BUDGET BREAKDOWN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✈️ FLIGHTS:
   • Budget option: ${random.randint(400, 600)}
   • Premium option: ${random.randint(800, 1200)}

🏨 ACCOMMODATION (total for {duration} nights):
   • Budget: ${random.randint(350, 560)}
   • Mid-range: ${random.randint(840, 1260)}
   • Luxury: ${random.randint(2100, 3500)}

🍽️ FOOD (estimated per day):
   • Budget meals: $30-50/day
   • Mixed dining: $50-80/day  
   • Fine dining: $80-150/day

🎯 ACTIVITIES:
   • Free activities: $0
   • Paid attractions: $15-40 each
   • Premium experiences: $50-100 each

💡 MONEY-SAVING TIPS:
   • Book flights 6-8 weeks in advance
   • Consider mid-week travel for lower costs
   • Mix street food with restaurant meals
   • Look for free walking tours
   • Use public transportation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 TRAVEL TIPS FOR {destination.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

• Best time to visit attractions: Early morning or late afternoon
• Local transportation: Use public transport for authentic experience
• Cultural etiquette: Research local customs and tipping practices
• Emergency contacts: Keep important numbers saved in your phone
• Travel insurance: Highly recommended for international trips

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ Generated by Travel Planner AI
🤖 Powered by Multi-Agent System | 🧠 GroqAI LLaMA-3
📅 Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Have an amazing trip! 🌟
"""

class TravelPlannerHandler(http.server.SimpleHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "message": "Travel Planner AI Backend is running!",
                "status": "healthy",
                "timestamp": datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "status": "healthy",
                "backend": "simplified",
                "timestamp": datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == '/plan-trip':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                request_data = json.loads(post_data.decode('utf-8'))
                
                # Extract data
                destination = request_data.get('destination', 'Paris')
                origin = request_data.get('origin', 'New York')
                start_date = request_data.get('start_date', '2024-06-01')
                end_date = request_data.get('end_date', '2024-06-07')
                budget = request_data.get('budget', 2000)
                duration = request_data.get('duration', 7)
                
                # Generate itinerary
                itinerary = generate_mock_itinerary(destination, origin, start_date, end_date, budget, duration)
                
                # Send response
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    "success": True,
                    "itinerary": itinerary,
                    "timestamp": datetime.now().isoformat(),
                    "user_input": request_data
                }
                
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    "success": False,
                    "error": f"Trip planning failed: {str(e)}",
                    "timestamp": datetime.now().isoformat()
                }
                
                self.wfile.write(json.dumps(response).encode())
        elif self.path == '/export-pdf':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                request_data = json.loads(post_data.decode('utf-8'))
                
                if not PDF_AVAILABLE:
                    self.send_response(503)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    response = {"success": False, "error": "PDF generation not available"}
                    self.wfile.write(json.dumps(response).encode())
                    return
                
                itinerary = request_data.get('itinerary', '')
                user_input = request_data.get('user_input', {})
                
                pdf_base64 = generate_itinerary_pdf(itinerary, user_input)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    "success": True,
                    "pdf_data": pdf_base64,
                    "filename": f"travel_itinerary_{user_input.get('destination', 'trip')}.pdf"
                }
                
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"success": False, "error": f"PDF generation failed: {str(e)}"}
                self.wfile.write(json.dumps(response).encode())
                
        elif self.path == '/send-email':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                request_data = json.loads(post_data.decode('utf-8'))
                
                if not COMMUNICATION_AVAILABLE:
                    self.send_response(503)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    response = {"success": False, "error": "Email functionality not available"}
                    self.wfile.write(json.dumps(response).encode())
                    return
                
                email = request_data.get('email', '')
                itinerary = request_data.get('itinerary', '')
                user_input = request_data.get('user_input', {})
                pdf_data = request_data.get('pdf_data')
                
                result = send_email_itinerary(email, itinerary, user_input, pdf_data)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                self.wfile.write(json.dumps(result).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"success": False, "error": f"Email sending failed: {str(e)}"}
                self.wfile.write(json.dumps(response).encode())
                
        elif self.path == '/send-whatsapp':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                request_data = json.loads(post_data.decode('utf-8'))
                
                if not COMMUNICATION_AVAILABLE:
                    self.send_response(503)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    response = {"success": False, "error": "WhatsApp functionality not available"}
                    self.wfile.write(json.dumps(response).encode())
                    return
                
                phone = request_data.get('phone', '')
                itinerary = request_data.get('itinerary', '')
                user_input = request_data.get('user_input', {})
                
                result = send_whatsapp_itinerary(phone, itinerary, user_input)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                self.wfile.write(json.dumps(result).encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"success": False, "error": f"WhatsApp sending failed: {str(e)}"}
                self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    PORT = 8000
    with socketserver.TCPServer(("", PORT), TravelPlannerHandler) as httpd:
        print(f"🚀 Travel Planner AI Backend running on http://localhost:{PORT}")
        print(f"📊 Health check: http://localhost:{PORT}/health")
        print(f"🌍 Plan trip: POST http://localhost:{PORT}/plan-trip")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped")
            httpd.shutdown()
