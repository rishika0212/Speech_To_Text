from pydub import AudioSegment
from shutil import which


audio=AudioSegment.from_mp3("example1.wav")

audio=audio+6
audio=audio*2
audeio=audio.fade_in(2000)

audio.export("mashup.mp3", format="mp3")
audio2=AudioSegment.from_mp3("mashup.mp3")
print("done")