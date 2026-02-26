# ml_service.py
import joblib


category_model = joblib.load("models/category_tfidf_lr_pipeline.pkl")
priority_model = joblib.load("models/priority_tfidf_lr_pipeline.pkl")

def predict_ml(text):
    category = category_model.predict([text])[0]
    priority = priority_model.predict([text])[0]
    return category, priority
