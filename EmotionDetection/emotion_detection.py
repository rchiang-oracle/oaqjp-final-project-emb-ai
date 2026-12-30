import json
import requests


def emotion_detector(text_to_analyze):
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    # Convert the response into a Python dictionary
    data = json.loads(response.text)

    # Extract the emotion scores
    emotions = data["emotionPredictions"][0]["emotion"]

    # Create a dictionary containing the five emotions
    scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"]
    }

    # Find the emotion with the highest score
    scores["dominant_emotion"] = max(scores, key=scores.get)

    return scores