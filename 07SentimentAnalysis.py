from openai import OpenAI

client=OpenAI(api_key="sk-proj-mgKIMoUer8JW6sF5Ic6ms9Acq_ZbcHK3mBmYyH-UVWxY4UusxnPXyooZ0V7-LnphCRkFJzi9qqIj-AeWwQj03ru1K6i5zllJ6K0zDOMgiW0h-8AdY692OTVrptpAkjOA83V5zE_MhoUgEcA")

def chat_gpt(prompt):
    response=client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()


review=input("Enter a review : ")
prompt='''
I am sending you a product review. understand the product category.
 analyze the sentiments in the review. Tell me the overall sentiment of the review text.
If it is a mix of sentiments, classify them into positive and 
negative. List the positive aspects of the review and negative
aspects of the review. Also give suggestion to production department
 the company to improve the product based on customer review.
'''
response=chat_gpt(prompt+": "+review)
print(response)