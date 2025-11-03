"""
LESSON 1: Basic Chat Model Initialization
==========================================

This lesson covers:
1. Loading environment variables securely
2. Initializing OpenAI chat models
3. Making basic chat completions

Key Concepts:
- dotenv: Loads environment variables from .env file
- ChatOpenAI: LangChain wrapper for OpenAI's chat models
- invoke(): Method to send messages and get responses
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# STEP 1: Load environment variables from .env file
# This keeps your API key secure and out of your code
load_dotenv()

# STEP 2: Get the API key from environment variables
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables!")

# STEP 3: Initialize the ChatOpenAI model
# Parameters:
# - model: The specific OpenAI model to use (gpt-3.5-turbo, gpt-4, etc.)
# - temperature: Controls randomness (0 = deterministic, 1 = creative)
# - api_key: Your OpenAI API key
chat_model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=api_key
)

# STEP 4: Test the model with a simple message
# invoke() takes a string and returns an AIMessage object
print("=== Testing Basic Chat Model ===\n")

response = chat_model.invoke("What is LangChain?")

print(f"Response: {response.content}\n")
print(f"Response Type: {type(response)}\n")

# You can also see metadata about the response
print(f"Model Used: {response.response_metadata.get('model_name', 'N/A')}")
print(f"Tokens Used: {response.response_metadata.get('token_usage', 'N/A')}")
