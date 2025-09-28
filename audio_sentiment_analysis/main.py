import json
from yt_extractor import download_audio, get_video_infos
from api import save_transcript

def save_video_sentiment(url):
    video_infos = get_video_infos(url)
    audio_filename = download_audio(url)
    title = video_infos['title']
    title=title.strip().replace(' ','_').replace('/','_')
    save_transcript(audio_filename, title,sentiment_analysis=True)

if __name__ == '__main__':
    #save_video_sentiment("https://www.youtube.com/watch?v=eu9krITz6NQ")

    with open("audio_sentiment_analysis\data\iPhone_15_Review_-_Great_and_Terrible_at_the_same_time_sentiments.json", "r") as f:
        data = json.load(f)
    
    positives = []
    negatives = []
    neutrals = []
    for result in data:
        text = result["text"]
        if result["sentiment"] == "POSITIVE":
            positives.append(text)
        elif result["sentiment"] == "NEGATIVE":
            negatives.append(text)
        else:
            neutrals.append(text)
        
    n_pos = len(positives)
    n_neg  = len(negatives)
    n_neut = len(neutrals)

    print("Num positives:", n_pos)
    print("Num negatives:", n_neg)
    print("Num neutrals:", n_neut)

    # ignore neutrals here
    r = n_pos / (n_pos + n_neg)
    print(f"Positive ratio: {r:.3f}")