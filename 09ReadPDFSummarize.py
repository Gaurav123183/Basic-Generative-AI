#pip install pymupdf
import fitz  # PyMuPDF

from openai import OpenAI

client=OpenAI(api_key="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")

def chat_gpt(prompt):
    response=client.chat.completions.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content.strip()


def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


print("Extracting text from PDF...")
pdf_file_path = "Report_Output.pdf"  # Replace with your PDF file path
extracted_text = extract_text_from_pdf(pdf_file_path)
#print("Extracted Text:")
#print(extracted_text)
print("Extraction complete.")  
print('-'*30)
print('SUMMARY: ') 

response=chat_gpt("summarize the given text in not more than 5 lines : "+extracted_text)
print(response)