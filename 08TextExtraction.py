import base64
from openai import OpenAI

client = OpenAI(api_key="sk-proj-mgKIMoUer8JW6sF5Ic6ms9Acq_ZbcHK3mBmYyH-UVWxY4UusxnPXyooZ0V7-LnphCRkFJzi9qqIj-AeWwQj03ru1K6i5zllJ6K0zDOMgiW0h-8AdY692OTVrptpAkjOA83V5zE_MhoUgEcA")  # 👈 Use your actual key

def encode_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode("utf-8")

def analyze_image(image_path, prompt="extract text from the image, identify the langauge and if it is not english, translate it in English"):
    base64_img = encode_image(image_path)
    image_url = f"data:image/jpeg;base64,{base64_img}"  # or image/png

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ],
        max_tokens=1000,
    )

    return response.choices[0].message.content

# Run it
img_path = "message.jpg"  # Replace with your file path
result = analyze_image(img_path)
print("Image Insight:\n", result)
