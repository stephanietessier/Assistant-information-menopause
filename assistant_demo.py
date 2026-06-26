from joblib import load
from utils import OUTPUT_DIR
from health_responses import build_response

MODEL_PATH = OUTPUT_DIR / "menopause_intent_model.joblib"

def answer_question(text):
    model = load(MODEL_PATH)
    intent = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]
    confidence = float(max(probabilities))
    response = build_response(intent, confidence, text)
    return intent, confidence, response

def main():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Lance d'abord : python src/train_intent_model.py")

    examples = [
        "J'ai des bouffées de chaleur la nuit, est-ce normal ?",
        "Je dors très mal depuis quelques mois",
        "Comment protéger mes os après la ménopause ?",
        "J'ai un saignement abondant après la ménopause",
    ]

    for text in examples:
        intent, confidence, response = answer_question(text)
        print("\\nQuestion :", text)
        print("Intention :", intent)
        print("Confiance :", round(confidence, 3))
        print("Réponse :", response)

if __name__ == "__main__":
    main()
