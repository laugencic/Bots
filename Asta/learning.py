# Audio file formats
# .mp,.flac,.wav


#Audio signal params

# num of channels>>1(mono) or 2(stereo)
# sample width>>number of bytes 
# framerate/sample-rate>>num of samples each second
# number of frames>>
# values of a frame>>

import wave
from pydub import AudioSegment

# audio=AudioSegment.from_file('rec1.M4A',format='m4a')
# audio.export('rec.wav',format='wav')

# print("Conversion complete")


#reading a wav file
obj=wave.open('rec.wav','rb')

# print("Channels:",obj.getnchannels())
# print("Width:",obj.getsampwidth())
# print("Frame-rate:",obj.getframerate())
# print("Num of frames:",obj.getnframes())
# print("Value of frames:",obj.getparams())

t_audio=obj.getnframes()/obj.getframerate()  #returns the duration of the audio
print(t_audio)


#plotting a wav
import matplotlib.pyplot as plt
import numpy as np

freq=obj.getframerate()
num=obj.getnframes()

signal=obj.readframes(-1)
z_audio=num/freq

print(z_audio)

signal_array=np.frombuffer(signal,)