import requests
import json
import time
from api_secrets import API_KEY_ASSEMBLYAI
import os


upload_endpoint = 'https://api.assemblyai.com/v2/upload'
transcript_endpoint = 'https://api.assemblyai.com/v2/transcript'

headers_auth_only = {'authorization': API_KEY_ASSEMBLYAI}

headers = {
    "authorization": API_KEY_ASSEMBLYAI,
    "content-type": "application/json"
}

CHUNK_SIZE = 5_242_880  # 5MB


def upload(filename):
    def read_file(filename):
        with open(filename, 'rb') as f:
            while True:
                data = f.read(CHUNK_SIZE)
                if not data:
                    break
                yield data

    upload_response = requests.post(upload_endpoint, headers=headers_auth_only, data=read_file(filename))
    return upload_response.json()['upload_url']


def transcribe(audio_url, sentiment_analysis):
    transcript_request = {
        'audio_url': audio_url,
        'sentiment_analysis': sentiment_analysis
    }

    transcript_response = requests.post(transcript_endpoint, json=transcript_request, headers=headers)
    response_json = transcript_response.json()

    # Debugging output
    print("AssemblyAI response:", response_json)

    if 'id' not in response_json:
        raise Exception(f"Transcription request failed: {response_json}")

    return response_json['id']


        
def poll(transcript_id):
    polling_endpoint = transcript_endpoint + '/' + transcript_id
    polling_response = requests.get(polling_endpoint, headers=headers)
    return polling_response.json()


def get_transcription_result_url(url, sentiment_analysis):
    transcribe_id = transcribe(url, sentiment_analysis)
    while True:
        data = poll(transcribe_id)
        print("Polling status:", data['status'])
        if data['status'] == 'completed':
            if sentiment_analysis and not data.get('sentiment_analysis_results'):
                print("Sentiment analysis not ready, continuing to poll...")
                time.sleep(30)
                continue
            print("Completed data:", data)
            return data, None
        elif data['status'] == 'error':
            return data, data['error']

        print("waiting for 30 seconds")
        time.sleep(30)
        
        
def save_transcript(filename, title, sentiment_analysis=False):
    temp_filename = filename
    upload_url = upload(filename)
    data, error = get_transcription_result_url(upload_url, sentiment_analysis)

    if error:
        print("Error!!!", error)
        return False

    data_dir = os.path.join("audio_sentiment_analysis", "data")
    os.makedirs(data_dir, exist_ok=True)

    if data.get('text'):
        filename = os.path.join(data_dir, title + '.txt')
        with open(filename, 'w', encoding="utf-8") as f:
            f.write(data['text'])

    if sentiment_analysis and data.get('sentiment_analysis_results'):
        filename = os.path.join(data_dir, title + '_sentiments.json')
        with open(filename, 'w', encoding="utf-8") as f:
            sentiments = data['sentiment_analysis_results']
            json.dump(sentiments, f, indent=4)

    print('Transcript saved')
    os.remove(temp_filename)  # Clean up temp file
    return True
