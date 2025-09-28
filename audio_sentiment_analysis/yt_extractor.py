import yt_dlp as youtube_dl
import os

def get_video_infos(url):
    ydl = youtube_dl.YoutubeDL()
    with ydl:
        result = ydl.extract_info(
            url,
            download=False
        )
    if 'entries' in result:
        return result['entries'][0]
    return result


def download_audio(url, output_filename='temp_audio.mp3'):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'temp_audio.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'temp_audio.mp3'

if __name__ == '__main__':
    download_audio("https://www.youtube.com/watch?v=eu9krITz6NQ")
    print("Audio downloaded")