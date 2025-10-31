from openai import OpenAI
client=OpenAI(api_key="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")

def chat_gpt(prompt):
    response=client.chat.completions.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()


prompt=input("Enter a prompt : ")
response=chat_gpt(prompt)
print(response)