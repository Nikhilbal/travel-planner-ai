#!/usr/bin/env python3
"""
PDF Generator for Travel Itineraries
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
import io
import base64
from datetime import datetime

def generate_itinerary_pdf(itinerary_text, user_input):
    """Generate PDF from itinerary text"""
    
    # Create a BytesIO buffer
    buffer = io.BytesIO()
    
    # Create the PDF document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18
    )
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=HexColor('#2563eb'),
        alignment=1  # Center alignment
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=20,
        textColor=HexColor('#1f2937')
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=12,
        fontName='Courier'  # Monospace font to preserve formatting
    )
    
    # Build the story
    story = []
    
    # Title
    story.append(Paragraph("🌍 Travel Planner AI", title_style))
    story.append(Paragraph("Your Personalized Travel Itinerary", subtitle_style))
    story.append(Spacer(1, 20))
    
    # Trip details
    destination = user_input.get('destination', 'Unknown')
    origin = user_input.get('origin', 'Unknown')
    start_date = user_input.get('start_date', 'Unknown')
    end_date = user_input.get('end_date', 'Unknown')
    budget = user_input.get('budget', 0)
    
    trip_details = f"""
<b>Trip Details:</b><br/>
📍 Destination: {destination}<br/>
🛫 Departure: {origin}<br/>
📅 Dates: {start_date} to {end_date}<br/>
💰 Budget: ${budget:,}<br/>
📄 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
    """
    
    story.append(Paragraph(trip_details, body_style))
    story.append(Spacer(1, 20))
    
    # Itinerary content
    # Split the itinerary into lines and convert to paragraphs
    lines = itinerary_text.split('\n')
    for line in lines:
        if line.strip():
            # Escape HTML characters and preserve formatting
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            story.append(Paragraph(line, body_style))
        else:
            story.append(Spacer(1, 6))
    
    # Build PDF
    doc.build(story)
    
    # Get PDF data
    pdf_data = buffer.getvalue()
    buffer.close()
    
    # Return base64 encoded PDF
    return base64.b64encode(pdf_data).decode('utf-8')

def create_pdf_download_response(pdf_base64, filename="travel_itinerary.pdf"):
    """Create a download response for PDF"""
    return {
        "pdf_data": pdf_base64,
        "filename": filename,
        "content_type": "application/pdf"
    }
