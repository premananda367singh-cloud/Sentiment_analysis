from transformers import pipeline
class Sentiment_Model:
    def __init__(self, modelname="distilbert-base-uncased-finetuned-sst-2-english"):
        self.model = pipeline("sentiment-analysis", model=modelname)

    def predict(self, text: str ) -> dict:
        result = self.model(text)[0]
        return {
            "label": result["label"],
            "confidence": float(result["score"])
        }