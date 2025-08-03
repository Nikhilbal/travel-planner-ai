# 🛫 🌍 Travel Planner AI

> **A comprehensive multi-agent travel planning system powered by CrewAI and GroqAI**

[![Next.js](https://img.shields.io/badge/Next.js-15.4.5-black)](https://nextjs.org/)
[![CrewAI](https://img.shields.io/badge/CrewAI-0.41.1-blue)](https://crewai.com/)
[![GroqAI](https://img.shields.io/badge/GroqAI-LLaMA--3-green)](https://groq.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-red)](https://fastapi.tiangolo.com/)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-🚀%20Available-success)](https://travel-planner-ai-nikhil.windsurf.build)

## 🌐 Live Demo

**🔗 [View Live Application](https://travel-planner-ai-nikhil.windsurf.build)**

Experience the full-featured travel planning AI in action! The demo showcases:
- Multi-agent AI system coordination
- Real-time itinerary generation
- Interactive travel planning interface
- Modern responsive design

## 🎯 Overview

Travel Planner AI is a sophisticated travel planning application that uses a multi-agent AI system to create personalized travel itineraries. The system employs 6 specialized AI agents working together to provide comprehensive travel recommendations from flights and hotels to restaurants and attractions.

### ✨ Key Features

- **🤖 Multi-Agent AI System**: 6 specialized agents (Planner, Flight Search, Hotel Search, Food, Sightseeing, Budget)
- **🧠 GroqAI Integration**: Powered by LLaMA-3 70B for intelligent reasoning
- **💰 Smart Budget Optimization**: Options from budget-friendly to luxury experiences
- **📅 Day-by-Day Scheduling**: Detailed itineraries with morning/afternoon/evening activities
- **🎨 Modern UI**: Beautiful Next.js frontend with Tailwind CSS
- **📱 Responsive Design**: Works perfectly on desktop and mobile
- **📧 Export Features**: PDF export, email sharing, WhatsApp integration
- **🔄 Real-time Planning**: Live updates during itinerary generation

## 🏗️ Architecture

### Backend (CrewAI Multi-Agent System)
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Planner Agent  │    │ Flight Search   │    │ Hotel Search    │
│  (Coordinator)  │    │     Agent       │    │     Agent       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Food Agent    │    │ Sightseeing     │    │  Budget Agent   │
│                 │    │     Agent       │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```
- **Hotel Agent**: Finds accommodations via Booking.com API
- **Sightseeing Agent**: Discovers attractions via Google Places API
- **Food Agent**: Recommends local cuisine and restaurants
- **Budget & Summary Agent**: Calculates costs and generates final itinerary

### Frontend (Next.js)
- Modern React-based UI with TypeScript
- Real-time trip planning interface
- Day-by-day itinerary display
- PDF export and sharing capabilities

## 🚀 Features

- ✈️ Flight search and comparison
- 🏨 Hotel recommendations (budget to luxury)
- 🗺️ Sightseeing spots with optimal timing
- 🍽️ Local food and restaurant suggestions
- 💰 Detailed budget breakdown
- 📅 Day-by-day schedule optimization
- 📧 Email/WhatsApp sharing (via Twilio)
- 📄 PDF export functionality
- 💾 Trip history with CrewAI memory

## 📁 Project Structure

```
travel-planner-ai/
├── backend/                    # CrewAI Cloud Backend
│   ├── src/
│   │   ├── agents/            # AI Agents
│   │   ├── tools/             # API Integration Tools
│   │   ├── workflows/         # CrewAI Workflows
│   │   └── utils/             # Helper Functions
│   ├── requirements.txt
│   ├── .env.example
│   └── crew.yaml
├── frontend/                   # Next.js Frontend
│   ├── src/
│   │   ├── app/               # App Router
│   │   ├── components/        # React Components
│   │   ├── lib/               # Utilities
│   │   └── types/             # TypeScript Types
│   ├── package.json
│   └── .env.local.example
└── docs/                      # Documentation
```

## 🔧 Setup Instructions

1. **Backend Setup** (CrewAI Cloud)
2. **Frontend Setup** (Next.js)
3. **API Configuration**
4. **Deployment**

## 💼 Professional Portfolio Section

### 🎆 Technical Achievements

**🤖 Advanced AI Architecture**
- Designed and implemented a sophisticated multi-agent system using CrewAI framework
- Orchestrated 6 specialized AI agents with complex inter-agent communication
- Integrated GroqAI's LLaMA-3 70B model for intelligent decision-making
- Implemented real-time agent coordination and task delegation

**🔗 Enterprise API Integration**
- Integrated multiple third-party APIs: Skyscanner (flights), Booking.com (hotels), Google Places (attractions)
- Built robust error handling and fallback mechanisms for API failures
- Implemented rate limiting and caching strategies for optimal performance
- Designed RESTful API endpoints with proper authentication and validation

**🎨 Modern Full-Stack Development**
- Built responsive React/Next.js frontend with TypeScript and Tailwind CSS
- Implemented server-side rendering (SSR) for optimal SEO and performance
- Created real-time UI updates during AI processing with WebSocket connections
- Developed PDF generation and multi-channel sharing (email, WhatsApp) features

**☁️ Cloud Architecture & DevOps**
- Deployed scalable application using Netlify with automated CI/CD pipeline
- Configured environment-specific deployments with proper secret management
- Implemented monitoring and logging for production troubleshooting
- Set up automated testing and deployment workflows

### 📊 Key Metrics & Impact

- **6 AI Agents** working in coordination for comprehensive travel planning
- **Real-time Processing** with live updates during itinerary generation
- **Multi-API Integration** handling 4+ external services simultaneously
- **Responsive Design** supporting desktop, tablet, and mobile interfaces
- **Export Capabilities** including PDF generation and social sharing

### 🔧 Technical Stack Mastery

**Backend Technologies:**
- Python, FastAPI, CrewAI Framework
- GroqAI, OpenAI API Integration
- RESTful API Design, WebSocket Communication
- Environment Configuration, Secret Management

**Frontend Technologies:**
- React 19, Next.js 15, TypeScript
- Tailwind CSS, Framer Motion
- Real-time UI Updates, Responsive Design
- PDF Generation, Social Media Integration

**DevOps & Deployment:**
- Netlify Deployment, CI/CD Pipelines
- Environment Management, Secret Handling
- Performance Optimization, SEO Implementation
- Monitoring, Logging, Error Tracking

### 🎯 Resume-Ready Bullet Points

✅ **"Architected and deployed a multi-agent AI travel planning system using CrewAI, coordinating 6 specialized agents to generate personalized itineraries with real-time processing"**

✅ **"Integrated 4+ enterprise APIs (Skyscanner, Booking.com, Google Places, Twilio) with robust error handling and performance optimization strategies"**

✅ **"Built full-stack application using Next.js 15, React 19, and TypeScript with responsive design, real-time updates, and PDF export functionality"**

✅ **"Implemented cloud deployment pipeline with Netlify, featuring automated CI/CD, environment management, and production monitoring"**

✅ **"Designed sophisticated AI agent orchestration system with inter-agent communication, task delegation, and intelligent decision-making capabilities"**
