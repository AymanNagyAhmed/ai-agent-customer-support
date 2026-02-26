import joblib

sentiment_model = joblib.load("models/sentiment_tfidf_lr_pipeline.pkl")

def analysis_sentiment(text):

    result = sentiment_model.predict([text])[0]

    return result
   
     


