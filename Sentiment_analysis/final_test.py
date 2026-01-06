# final_test.py
print("🚀 Testing complete pipeline...")

from services.inference import run_sentimentmodel

# Test it
test_texts = [
    "I love programming!",
    "This is terrible.",
    "The weather is nice today.",
    "I'm feeling disappointed."
]

for text in test_texts:
    result = run_sentimentmodel(text)
    sentiment = "😊" if result["label"] == "POSITIVE" else "😞"
    print(f"{sentiment} '{text[:30]}...' → {result['label']} ({result['confidence']:.2%})")