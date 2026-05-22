from dotenv import load_dotenv
import os
from langchain_huggingface import HuggingFaceEndpoint
from langgraph.checkpoint.memory import InMemorySaver 
load_dotenv()

HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint

# Store chat history
chat_memory = {}

def oss_Model(thread_id: int | str, prompt: str):

    model = HuggingFaceEndpoint(
        repo_id="mistralai/Mistral-Nemo-Base-2407",
        max_new_tokens=200,
        do_sample=False,
        huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
    )

    # Create thread if not exists
    if thread_id not in chat_memory:
        chat_memory[thread_id] = []

    # Store user message
    chat_memory[thread_id].append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Convert history into prompt
    conversation = ""

    for msg in chat_memory[thread_id]:

        if msg["role"] == "user":
            conversation += f"User: {msg['content']}\n"

        else:
            conversation += f"Assistant: {msg['content']}\n"

    conversation += "Assistant:"

    # Generate response
    response = model.invoke(conversation)

    # Store assistant response
    chat_memory[thread_id].append(
        {
            "role": "assistant",
            "content": response
        }
    )

    return response