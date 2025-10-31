import openai
openai.api_key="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"
prompt=input('Enter image idea : ')
response=openai.images.generate(
    model="dall-e-3",
    prompt=prompt,
    size="1024x1024",
    quality="standard",
    n=1
)
image_url=response.data[0].url
print('Image URL :',image_url)