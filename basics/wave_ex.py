import wave

obj=wave.open('example1.wav', 'rb')
print("Number of channels:", obj.getnchannels())
print("Sample width (in bytes):", obj.getsampwidth())
print("Frame rate (sample rate):", obj.getframerate()) 
print("Number of frames:", obj.getnframes())
print("Parameters:", obj.getparams())

t_audio=obj.getnframes()/obj.getframerate()
print("Duration (in seconds):", t_audio)

frames=obj.readframes(-1)
print("Type of frames:", type(frames))
print(type(frames[0]))
print("Length of frames:", len(frames)/2)
obj.close()

obj_new=wave.open('example2.wav', 'wb')
obj_new.setnchannels(1)
obj_new.setsampwidth(2)
obj_new.setframerate(44100)

obj_new.writeframes(frames)
obj_new.close()
