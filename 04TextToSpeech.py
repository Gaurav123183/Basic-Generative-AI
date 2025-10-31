import openai

openai.api_key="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" 

#text="Welcome to Soham Global, a Microsoft and AWS partner company having industry experience of more than 21 years"

file=open("demo.txt.txt","r")
text=file.read()

#alloy, echo, fable, onyx, nova, shimmer
voice="echo"

response=openai.audio.speech.create(
    model="tts-1-hd",
    voice=voice,
    input=text
)
#save the audio in mp3 file
with open("speech.mp3","wb") as f:
    f.write(response.content)
print('speech file created...')