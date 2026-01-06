from models.sentimentmodel import Sentiment_Model
sentiment_model = Sentiment_Model()
def run_sentimentmodel(text: str)-> dict:
    return sentiment_model.predict(text)