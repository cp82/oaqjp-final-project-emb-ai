import requests
import json


def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    myobj = { "raw_document": { "text": text_to_analyze } }
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json = myobj, headers=header)
    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        emotion_dictionary = formatted_response['emotionPredictions'][0]['emotion']
        result = {
                    'anger': emotion_dictionary['anger'],
                    'disgust': emotion_dictionary['disgust'],
                    'fear': emotion_dictionary['fear'],
                    'joy': emotion_dictionary['joy'],
                    'sadness': emotion_dictionary['sadness'],
                    'dominant_emotion': max(emotion_dictionary, key = emotion_dictionary.get)
            }

    elif response.status_code == 400:
        result = {
                    'anger': None,
                    'disgust': None,
                    'fear': None,
                    'joy': None,
                    'sadness': None,
                    'dominant_emotion': None
            }
    return result
