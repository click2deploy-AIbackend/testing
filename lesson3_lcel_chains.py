"""
LESSON 3: LCEL Chains (LangChain Expression Language)
======================================================

This lesson covers:
1. Understanding LCEL pipe operator (|)
2. Building chains with PromptTemplate | Model | OutputParser
3. Using StrOutputParser for clean string output
4. Chaining multiple components together

Key Concepts:
- LCEL: Modern way to build chains in LangChain
- Pipe operator (|): Connects components in a chain
- StrOutputParser: Extracts string content from AIMessage objects
- Chains are composable and reusable
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser

load_dotenv()

# Initialize chat model
chat_model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

print("=== EXAMPLE 1: Basic Chain without Parser ===\n")

# Create a simple prompt template
prompt = ChatPromptTemplate.from_template("Tell me a joke about {topic}")

# Build a chain: Prompt -> Model
# The | operator pipes the output of one component to the next
basic_chain = prompt | chat_model

# Invoke the chain
response = basic_chain.invoke({"topic": "Python programming"})

print(f"Response Type: {type(response)}")
print(f"Response Content: {response.content}\n")

print("="*60 + "\n")
print("=== EXAMPLE 2: Chain with StrOutputParser ===\n")

# Add StrOutputParser to get clean string output
# Chain: Prompt -> Model -> OutputParser
parser = StrOutputParser()
chain_with_parser = prompt | chat_model | parser

# Now the output is a clean string, not an AIMessage object
response = chain_with_parser.invoke({"topic": "databases"})

print(f"Response Type: {type(response)}")
print(f"Response: {response}\n")

print("="*60 + "\n")
print("=== EXAMPLE 3: Complex Chain with System Message ===\n")

# Create a more complex prompt with system and human messages
complex_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}. Respond in a {tone} manner."),
    ("human", "{question}")
])

# Build the chain
complex_chain = complex_prompt | chat_model | StrOutputParser()

# Invoke with multiple variables
response = complex_chain.invoke({
    "role": "helpful coding assistant",
    "tone": "friendly and encouraging",
    "question": "How do I learn Python effectively?"
})

print(f"Response: {response}\n")

print("="*60 + "\n")
print("=== EXAMPLE 4: Reusable Chains ===\n")

# Create a translator chain
translator_prompt = ChatPromptTemplate.from_template(
    "Translate the following text to {language}:\n\n{text}"
)

translator_chain = translator_prompt | chat_model | StrOutputParser()

# Use the same chain multiple times with different inputs
languages = ["Spanish", "French", "German"]
text = "Hello, how are you today?"

for lang in languages:
    translation = translator_chain.invoke({"language": lang, "text": text})
    print(f"{lang}: {translation}")

print("\n" + "="*60 + "\n")
print("=== EXAMPLE 5: Understanding the Flow ===\n")

# Let's break down what happens in a chain:
# 1. Input dict goes to the prompt template
# 2. Prompt template formats the message
# 3. Formatted message goes to the chat model
# 4. Chat model returns an AIMessage
# 5. StrOutputParser extracts the string content

explanation_prompt = ChatPromptTemplate.from_template(
    "Explain {concept} in simple terms."
)

# Create chain
explanation_chain = explanation_prompt | chat_model | StrOutputParser()

print("Chain components:")
print(f"1. Prompt Template: {type(explanation_prompt)}")
print(f"2. Chat Model: {type(chat_model)}")
print(f"3. Output Parser: {type(parser)}\n")

result = explanation_chain.invoke({"concept": "machine learning"})
print(f"Final Result: {result}\n")

print("="*60 + "\n")
print("=== Key Takeaways ===")
print("1. LCEL uses the pipe operator (|) to chain components")
print("2. Basic chain structure: Prompt | Model | Parser")
print("3. StrOutputParser() converts AIMessage to clean string")
print("4. Chains are reusable with different inputs")
print("5. Each component in the chain processes and passes data forward")
print("\nBenefits of LCEL:")
print("- Clear, readable syntax")
print("- Easy to compose and modify")
print("- Supports async operations")
print("- Enables streaming responses")
