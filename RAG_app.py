
# Logging configuration
import logging
import warnings

# Set log levels to ERROR
logging.getLogger('langchain.text_splitter').setLevel(logging.ERROR)

# Set transformers logging to ERROR (if available)
try:
    from transformers.utils import logging as hf_logging
    hf_logging.set_verbosity_error()
except ImportError:
    try:
        import transformers
        transformers.logging.set_verbosity_error()
    except (ImportError, AttributeError):
        pass

# Filter Python warnings
warnings.filterwarnings('ignore')

# Load environment variables and set OpenAI API key
from dotenv import load_dotenv
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

load_dotenv()

# Configuration variables
chunk_size = 500
chunk_overlap = 50
model_name = "sentence-transformers/all-distilroberta-v1"
top_k = 5

# Read document contents
with open('Selected_Document.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# Split text into chunks
from langchain.text_splitter import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    separators=['\n\n', '\n', ' ', ''],
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap
)
chunks = text_splitter.split_text(text)

# Create embeddings and FAISS index
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

model = SentenceTransformer(model_name)
embeddings = model.encode(chunks, show_progress_bar=False)
embeddings = np.array(embeddings, dtype=np.float32)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

def retrieve_chunks(question, k=top_k):
    q_vec = model.encode([question], show_progress_bar=False)
    q_arr = np.array(q_vec, dtype=np.float32)
    _, I = index.search(q_arr, k)
    return [chunks[i] for i in I[0]]

def answer_question(question):
    """
    Answer a question using retrieved document chunks and OpenAI GPT.
    
    Args:
        question (str): The question to answer
        
    Returns:
        str: The assistant's answer based on the retrieved context
    """
    # Retrieve relevant text chunks
    relevant_chunks = retrieve_chunks(question)

    # Join chunks into context string
    context = '\n\n'.join(relevant_chunks)

    # Define system prompt
    system_prompt = "You are a knowledgeable assistant that answers questions based on the provided context. If the answer is not in the context, say you don't know."

    # Build user prompt with context and question
    user_prompt = f"""Context:
{context}

Question: {question}
Answer:"""

    # Call OpenAI API
    resp = client.chat.completions.create(model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ],
    temperature=0.0,
    max_tokens=500)

    # Return the assistant's response
    return resp.choices[0].message.content.strip()

if __name__ == "__main__":
    print("Enter 'exit' or 'quit' to end.")
    while True:
        question = input("Your question: ")
        if question.lower() in ("exit","quit"):
            break
        print("Answer:", answer_question(question))