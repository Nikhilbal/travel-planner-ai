# 🚀 Travel Planner AI - Deployment Guide

This guide will help you deploy your Travel Planner AI application to production.

## 📋 Prerequisites

- OpenAI API Key (required)
- CrewAI API Key (optional, for enhanced features)
- External API Keys (optional, for real data):
  - Skyscanner API Key
  - Booking.com API Key
  - Google Places API Key
  - Twilio API Key (for notifications)

## 🔧 Local Development Setup

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env file with your API keys
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the backend server:**
   ```bash
   python start.py
   ```
   Or manually:
   ```bash
   cd src && uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Set up environment:**
   ```bash
   cp env.example .env.local
   # Edit .env.local if needed (default backend URL is http://localhost:8000)
   ```

4. **Start the development server:**
   ```bash
   npm run dev
   ```

5. **Open your browser:**
   Navigate to `http://localhost:3000`

## 🌐 Production Deployment

### Backend Deployment (CrewAI Cloud)

1. **Install CrewAI CLI:**
   ```bash
   pip install crewai-cli
   ```

2. **Login to CrewAI Cloud:**
   ```bash
   crewai login
   ```

3. **Initialize CrewAI project:**
   ```bash
   cd backend
   crewai create project travel-planner-ai
   ```

4. **Configure crew.yaml:**
   - Ensure your `crew.yaml` is properly configured
   - Add all required environment variables

5. **Deploy to CrewAI Cloud:**
   ```bash
   crewai deploy
   ```

6. **Set environment variables in CrewAI Cloud:**
   ```bash
   crewai env set OPENAI_API_KEY=your_key_here
   crewai env set OPENAI_MODEL=gpt-4o
   # Add other API keys as needed
   ```

### Frontend Deployment (Vercel)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

3. **Deploy to Vercel:**
   ```bash
   vercel
   ```

4. **Configure environment variables in Vercel:**
   - Go to your Vercel dashboard
   - Navigate to your project settings
   - Add environment variables:
     - `NEXT_PUBLIC_API_URL`: Your CrewAI Cloud backend URL
     - `NEXT_PUBLIC_API_TIMEOUT`: 30000

5. **Update backend CORS settings:**
   Update your backend `.env` to include your Vercel domain:
   ```
   ALLOWED_ORIGINS=http://localhost:3000,https://your-app.vercel.app
   ```

## 🔐 API Key Configuration

### Required API Keys

1. **OpenAI API Key** (Required):
   - Get from: https://platform.openai.com/api-keys
   - Used for: AI agent reasoning and planning

2. **CrewAI API Key** (Optional):
   - Get from: https://app.crewai.com
   - Used for: Enhanced multi-agent orchestration

### Optional API Keys (for real data)

3. **Skyscanner API Key**:
   - Get from: https://developers.skyscanner.net/
   - Used for: Real flight data

4. **Booking.com API Key**:
   - Get from: https://developers.booking.com/
   - Used for: Real hotel data

5. **Google Places API Key**:
   - Get from: https://developers.google.com/maps/documentation/places/web-service
   - Used for: Real attraction and restaurant data

6. **Twilio API Key**:
   - Get from: https://www.twilio.com/console
   - Used for: SMS/WhatsApp notifications

## 🧪 Testing the Deployment

### Backend Health Check
```bash
curl https://your-backend-url.com/health
```

### Frontend Connectivity
1. Open your deployed frontend URL
2. Check the backend status indicator in the header
3. Try planning a sample trip

## 📊 Monitoring and Logs

### CrewAI Cloud Monitoring
```bash
crewai logs --follow
crewai status
```

### Vercel Monitoring
- Check the Vercel dashboard for deployment status
- Monitor function logs and analytics

## 🔧 Troubleshooting

### Common Issues

1. **Backend not responding:**
   - Check API key configuration
   - Verify CrewAI Cloud deployment status
   - Check CORS settings

2. **Frontend can't connect to backend:**
   - Verify `NEXT_PUBLIC_API_URL` environment variable
   - Check network connectivity
   - Ensure backend is deployed and running

3. **API rate limits:**
   - Monitor OpenAI API usage
   - Implement request throttling if needed
   - Consider upgrading API plans

### Debug Commands

```bash
# Check backend logs
crewai logs

# Test backend locally
python backend/start.py

# Test frontend locally
cd frontend && npm run dev

# Check environment variables
env | grep -E "(OPENAI|CREWAI|NEXT_PUBLIC)"
```

## 🚀 Performance Optimization

### Backend Optimization
- Enable caching for API responses
- Implement request queuing for high traffic
- Monitor agent execution times

### Frontend Optimization
- Enable Next.js static generation where possible
- Implement loading states and error boundaries
- Optimize images and assets

## 🔒 Security Best Practices

1. **Never commit API keys to version control**
2. **Use environment variables for all secrets**
3. **Enable HTTPS in production**
4. **Implement rate limiting**
5. **Monitor API usage and costs**
6. **Regular security updates**

## 📈 Scaling Considerations

### High Traffic Scenarios
- Consider implementing Redis for caching
- Use CDN for static assets
- Monitor and scale CrewAI Cloud resources
- Implement database for trip history

### Cost Optimization
- Monitor OpenAI API usage
- Implement request caching
- Use cheaper models for non-critical operations
- Set up billing alerts

## 🎯 Production Checklist

- [ ] All API keys configured
- [ ] Backend deployed to CrewAI Cloud
- [ ] Frontend deployed to Vercel
- [ ] CORS properly configured
- [ ] Environment variables set
- [ ] Health checks passing
- [ ] Error monitoring enabled
- [ ] Performance monitoring enabled
- [ ] Security measures implemented
- [ ] Backup and recovery plan
- [ ] Documentation updated

## 📞 Support

For issues with:
- **CrewAI**: Check CrewAI documentation and community
- **Vercel**: Check Vercel documentation and support
- **OpenAI**: Check OpenAI documentation and status page
- **This Application**: Check GitHub issues or create new ones

---

🎉 **Congratulations!** Your Travel Planner AI is now ready for production use!
