readme_content = '''
# FinGuide - Personal Finance Chatbot

A comprehensive personal finance assistant built with Streamlit, FastAPI, and IBM Granite AI model integration.

## Features

- 💬 **Intelligent Chat Interface**: Natural conversation about financial topics
- 📊 **Personal Dashboard**: Real-time financial metrics and visualizations
- 🎯 **Goal-Based Planning**: Customized advice for your financial objectives
- 💰 **Tax Optimization**: Indian tax law compliance (80C, 80D, NPS)
- 📈 **Investment Guidance**: SIP, mutual funds, portfolio allocation
- 🚨 **Emergency Fund Planning**: Build financial safety net
- 💡 **Smart Recommendations**: AI-powered personalized advice

## Tech Stack

- **Frontend**: Streamlit with custom CSS
- **Backend**: FastAPI with async support
- **AI Model**: IBM Granite (via Hugging Face)
- **Visualization**: Plotly charts
- **Deployment**: Streamlit Community Cloud

## Installation & Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd finguide-chatbot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Setup
Create `.env` file:
```
IBM_API_KEY=your_ibm_huggingface_api_key
BACKEND_URL=http://localhost:8000
```

### 4. Run Backend
```bash
python backend.py
# Or with uvicorn: uvicorn backend:app --reload
```

### 5. Run Frontend
```bash
streamlit run app.py
```

## Project Structure

```
finguide-chatbot/
├── app.py                      # Streamlit frontend
├── backend.py                  # FastAPI backend
├── models/
│   └── financial_advisor.py    # Core financial logic
├── utils/
│   └── helpers.py             # Financial calculations
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables
└── README.md                  # Documentation
```

## Key Components

### 1. Streamlit Frontend (app.py)
- Interactive chat interface
- User profile management
- Financial dashboard with metrics
- Real-time visualizations
- Quick action buttons

### 2. FastAPI Backend (backend.py)
- RESTful API endpoints
- Chat processing
- User profile management
- Health checks
- CORS support for frontend

### 3. Financial Advisor (models/financial_advisor.py)
- IBM Granite model integration
- Personalized advice generation
- Rule-based fallbacks
- Indian financial product knowledge

### 4. Financial Calculator (utils/helpers.py)
- SIP return calculations
- Emergency fund planning
- Tax saving computations
- Portfolio allocation logic

## Deployment Options

### Option 1: Streamlit Community Cloud
1. Push code to GitHub repository
2. Connect to Streamlit Cloud: https://share.streamlit.io/
3. Deploy with one click
4. Add environment variables in cloud settings

### Option 2: Heroku
```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0" > Procfile

# Deploy
heroku create finguide-app
git push heroku main
```

### Option 3: Local Development
```bash
# Terminal 1: Backend
python backend.py

# Terminal 2: Frontend  
streamlit run app.py
```

## Usage Guide

### 1. Profile Setup
- Enter basic information in sidebar
- Set financial goals and risk tolerance
- Update employment type for tax advice

### 2. Chat Interface
- Ask natural language questions
- Get personalized advice based on profile
- Use quick action buttons for common queries

### 3. Dashboard
- View real-time financial metrics
- Track budget allocation
- Monitor goal progress

## Example Queries

- "Help me create a monthly budget"
- "Best tax-saving investments for ₹50,000 income?"
- "I want to start SIP with ₹5,000 monthly"
- "How to build emergency fund in 1 year?"
- "Should I invest in PPF or ELSS?"

## API Integration

### IBM Granite Model Setup
1. Get API key from Hugging Face
2. Update `IBM_API_KEY` in environment
3. Model endpoint: `ibm-granite/granite-3b-code-instruct`

### Financial Data APIs (Optional)
- NSE/BSE stock data
- Mutual fund NAV data
- Real-time market data

## Features Roadmap

- [ ] Real bank account integration
- [ ] Advanced portfolio analytics
- [ ] PDF report generation
- [ ] Mobile app version
- [ ] Voice interface
- [ ] Multi-language support

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push branch: `git push origin feature-name`
5. Submit pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- Create GitHub issue
- Email: support@finguide.com
- Documentation: Wiki section

---

**Disclaimer**: FinGuide provides educational financial information only. Always consult certified financial advisors for personalized advice.
'''