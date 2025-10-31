import openai

client=openai.OpenAI(api_key="sk-proj-mgKIMoUer8JW6sF5Ic6ms9Acq_ZbcHK3mBmYyH-UVWxY4UusxnPXyooZ0V7-LnphCRkFJzi9qqIj-AeWwQj03ru1K6i5zllJ6K0zDOMgiW0h-8AdY692OTVrptpAkjOA83V5zE_MhoUgEcA")

with open("output_speech.mp3","rb") as audio_file:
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
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()

prompt="translate the given text in Punjabi : "+transcript.text
response=chat_gpt(prompt)
print(response)