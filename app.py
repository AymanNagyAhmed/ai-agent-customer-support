from fastapi import FastAPI
from services.ml_service import predict_ml
from services.nlp_service import analysis_sentiment
from services.rag_service import rag_response

app = FastAPI()

@app.post("/ticket")
def process_ticket(ticket:dict):

    text = ticket["title"] + " " + ticket["description"]
     
    category, priority = predict_ml(text)
    sentiment = analysis_sentiment(text)
    solution = rag_response(text,category)
    
    return { "category":category, "priority":priority, "sentiment": sentiment, "suggested_solution":solution


        }
     
     


