backend_code = '''
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import os
import json
import requests
from datetime import datetime
import uvicorn

# Import local modules
from models.financial_advisor import FinancialAdvisor
from utils.helpers import FinancialCalculator

app = FastAPI(title="FinGuide API", version="1.0.0")

# CORS middleware for Streamlit
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize financial advisor
advisor = FinancialAdvisor()
calculator = FinancialCalculator()

class ChatRequest(BaseModel):
    message: str
    user_profile: Dict

class ChatResponse(BaseModel):
    response: str
    recommendations: Optional[List[str]] = None
    calculations: Optional[Dict] = None

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Main chat endpoint for financial advice"""
    
    try:
        # Process user message with financial advisor
        response = await advisor.generate_response(
            message=request.message,
            user_profile=request.user_profile
        )
        
        # Generate recommendations
        recommendations = advisor.get_recommendations(request.user_profile)
        
        # Calculate financial metrics
        calculations = calculator.calculate_metrics(request.user_profile)
        
        return ChatResponse(
            response=response,
            recommendations=recommendations,
            calculations=calculations
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/financial-summary/{user_id}")
async def get_financial_summary(user_id: str):
    """Get comprehensive financial summary for user"""
    # In production, fetch from database
    return {"message": "Financial summary endpoint - implement with real user data"}

if _name_ == "_main_":
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''