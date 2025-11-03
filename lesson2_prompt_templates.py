"""
LESSON 2: Prompt Templates
===========================

This lesson covers:
1. Creating prompt templates with variables
2. Using SystemMessagePromptTemplate
3. Using HumanMessagePromptTemplate
4. Combining templates with ChatPromptTemplate

Key Concepts:
- Templates allow you to reuse prompt structures with different inputs
- System messages set the AI's behavior and role
- Human messages are the user's input
- Variables are injected using {variable_name} syntax
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

load_dotenv()

# Initialize chat model
chat_model = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

print("=== EXAMPLE 1: Basic Prompt Template ===\n")

# Create a simple template with one variable
simple_template = ChatPromptTemplate.from_template(
    "Tell me a {adjective} joke about {topic}"
)

# Format the template with actual values
formatted_prompt = simple_template.format(adjective="funny", topic="programming")
print(f"Formatted Prompt: {formatted_prompt}\n")

# Use the template directly with invoke
response = chat_model.invoke(simple_template.format_messages(adjective="funny", topic="programming"))
print(f"Response: {response.content}\n")

print("\n" + "="*50 + "\n")
print("=== EXAMPLE 2: System + Human Message Templates ===\n")

# Create separate system and human message templates
# System message: Sets the AI's role and behavior
system_template = SystemMessagePromptTemplate.from_template(
    "You are a {role}. Your responses should be {style}."
)

# Human message: The actual user query
human_template = HumanMessagePromptTemplate.from_template(
    "{user_question}"
)

# Combine them into a chat prompt
chat_prompt = ChatPromptTemplate.from_messages([
    system_template,
    human_template
])

# Format and send
messages = chat_prompt.format_messages(
    role="professional software engineer",
    style="concise and technical",
    user_question="What is the difference between a list and a tuple in Python?"
)

print("Messages being sent:")
for msg in messages:
    print(f"  - {msg.__class__.__name__}: {msg.content}")
print()

response = chat_model.invoke(messages)
print(f"Response: {response.content}\n")

print("\n" + "="*50 + "\n")
print("=== EXAMPLE 3: Multi-Variable Templates ===\n")

# Create a template with multiple variables
tutor_system = SystemMessagePromptTemplate.from_template(
    """You are a {subject} tutor for {level} students.
Your teaching style is {teaching_style}.
Always include examples in your explanations."""
)

tutor_human = HumanMessagePromptTemplate.from_template(
    "Explain {concept} to me."
)

tutor_prompt = ChatPromptTemplate.from_messages([
    tutor_system,
    tutor_human
])

# Test with different values
messages = tutor_prompt.format_messages(
    subject="mathematics",
    level="high school",
    teaching_style="patient and encouraging",
    concept="derivatives"
)

response = chat_model.invoke(messages)
print(f"Response: {response.content}\n")

print("\n" + "="*50 + "\n")
print("=== Key Takeaways ===")
print("1. Templates let you reuse prompt structures with different inputs")
print("2. Use {variable_name} syntax for variable injection")
print("3. SystemMessagePromptTemplate sets the AI's behavior")
print("4. HumanMessagePromptTemplate contains the user's query")
print("5. ChatPromptTemplate.from_messages() combines multiple templates")
