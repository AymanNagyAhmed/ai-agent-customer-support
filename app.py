from fastapi import FastAPI
from services.ml_service import predict_ml
from services.nlp_service import analysis_sentiment
from services.rag_service import rag_response
from pydantic import BaseModel

app = FastAPI()

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok"}

class Ticket(BaseModel):
    title: str
    description: str

@app.post("/ticket")
def process_ticket(ticket: Ticket):
    """Process a support ticket with ML categorization, sentiment analysis, and RAG-based solution"""
    try:
        text = ticket.title + " " + ticket.description
        
        # ML predictions
        category, priority = predict_ml(text)
        sentiment = analysis_sentiment(text)
        
        # RAG-based solution (with error handling for Ollama)
        try:
            solution = rag_response(text, category, priority, sentiment)
        except Exception as e:
            print(f"RAG error: {e}")
            solution = f"Unable to generate AI solution. Please contact support. (Error: {str(e)})"
        
        return {
            "category": category,
            "priority": priority,
            "sentiment": sentiment,
            "suggested_solution": solution
        }
    except Exception as e:
        return {
            "error": str(e),
            "category": "unknown",
            "priority": "unknown",
            "sentiment": "unknown",
            "suggested_solution": "Please check your input and try again."
        }




