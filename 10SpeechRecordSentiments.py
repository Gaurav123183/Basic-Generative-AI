#pip install openai sounddevice scipy

from openai import OpenAI

client=OpenAI(api_key="sk-proj-mgKIMoUer8JW6sF5Ic6ms9Acq_ZbcHK3mBmYyH-UVWxY4UusxnPXyooZ0V7-LnphCRkFJzi9qqIj-AeWwQj03ru1K6i5zllJ6K0zDOMgiW0h-8AdY692OTVrptpAkjOA83V5zE_MhoUgEcA")

def record_audio(duration=5, fs=44100):
    print("🎙️ Recording...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    print("✅ Recording finished.")
    return audio, fs
def save_audio(audio, fs, filename='output.wav'):
    print(f"💾 Saving audio to {filename}...")
    write(filename, fs, audio)
    print("✅ Audio saved successfully.")   
def play_audio(audio, fs):
    print("🔊 Playing audio...")
    sd.play(audio, fs)
    sd.wait()
    print("✅ Audio playback finished.")

import sounddevice as sd
from scipy.io.wavfile import write      
import os

duration = 15  # seconds
fs = 44100  # Sample rate
audio, fs = record_audio(duration, fs)
save_audio(audio, fs, 'output.wav')
play_audio(audio, fs)

with open("output.wav","rb") as audio_file:
    transcript=client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file,
        language="en"
    )

print('transcripted text : ')
#file=open("trtext.txt","w")
#file.write(transcript.text)
print(transcript.text)

def chat_gpt(prompt):
    response=client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()

prompt="Find out the subject of the text and do detailed sentiment analysis of the text : "+transcript.text
response=chat_gpt(prompt)
print(response)