# 🤖 Multi-Prompt Q&A System - LangChain Learning Project

A comprehensive educational project demonstrating LangChain fundamentals through a practical Q&A system that intelligently routes questions to specialized prompt templates.

---

## 📚 Table of Contents

- [Project Overview](#project-overview)
- [Learning Objectives](#learning-objectives)
- [Setup Instructions](#setup-instructions)
- [Project Structure](#project-structure)
- [Core Concepts Explained](#core-concepts-explained)
- [How to Use](#how-to-use)
- [Advanced Topics](#advanced-topics)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

This project builds a **Multi-Prompt Q&A System** that:

1. **Classifies queries** as technical or conversational
2. **Routes questions** to specialized prompt templates
3. **Delivers optimized responses** based on query type
4. **Demonstrates LCEL** (LangChain Expression Language) patterns

**Why This Matters:** Real-world AI applications need different prompt strategies for different contexts. This project teaches you how to build intelligent routing systems.

---

## 🎓 Learning Objectives

By completing this project, you'll master:

### ✅ 1. Python Environment Setup
- Virtual environment management
- Dependency installation with pip
- Environment variable configuration

### ✅ 2. OpenAI API Integration
- Secure API key management with `.env` files
- ChatOpenAI model initialization
- Temperature and model parameter tuning

### ✅ 3. Prompt Engineering
- `SystemMessagePromptTemplate` - Setting AI behavior
- `HumanMessagePromptTemplate` - User input handling
- `ChatPromptTemplate` - Combining message types
- Variable injection with `{variable_name}` syntax

### ✅ 4. LCEL Chains
- Pipe operator (`|`) syntax
- Chain composition: `Prompt | Model | Parser`
- `StrOutputParser()` for clean output
- Reusable chain patterns

### ✅ 5. System Architecture
- Class-based design patterns
- Query classification logic
- Multi-chain routing
- Interactive CLI applications

---

## 🚀 Setup Instructions

### Step 1: Create Virtual Environment

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

**Why?** Virtual environments isolate project dependencies from your system Python.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**What gets installed:**
- `langchain` - Core LangChain framework
- `langchain-openai` - OpenAI integrations
- `python-dotenv` - Environment variable loader

### Step 3: Configure API Key

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

3. Get your API key from: [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

**Security Note:** Never commit `.env` to version control! It's already in `.gitignore`.

### Step 4: Verify Setup

```bash
python lesson1_basic_chat_model.py
```

If you see a response, you're ready to go! 🎉

---

## 📁 Project Structure

```
ai_agent/
│
├── .env                          # Your API keys (DO NOT COMMIT)
├── .env.example                  # Template for .env
├── .gitignore                    # Protects sensitive files
├── requirements.txt              # Python dependencies
├── README.md                     # This file
│
├── lesson1_basic_chat_model.py   # 📖 Learn: Model initialization
├── lesson2_prompt_templates.py   # 📖 Learn: Template creation
├── lesson3_lcel_chains.py        # 📖 Learn: Chain building
│
├── multi_prompt_qa_system.py     # 🎯 Main project
└── test_qa_system.py             # 🧪 Comprehensive tests
```

---

## 🧠 Core Concepts Explained

### 1. Environment Variables & API Keys

**Problem:** Hardcoding API keys in code is insecure.

**Solution:** Use `.env` files with `python-dotenv`:

```python
from dotenv import load_dotenv
import os

load_dotenv()  # Loads .env file
api_key = os.getenv("OPENAI_API_KEY")  # Retrieves key
```

**Best Practices:**
- ✅ Store keys in `.env`
- ✅ Add `.env` to `.gitignore`
- ✅ Share `.env.example` as a template
- ❌ Never commit actual keys

---

### 2. ChatOpenAI Initialization

**What it does:** Creates a connection to OpenAI's chat models.

```python
from langchain_openai import ChatOpenAI

chat_model = ChatOpenAI(
    model="gpt-3.5-turbo",    # Model version
    temperature=0.7,           # Creativity (0-1)
    api_key=api_key           # Your key
)
```

**Key Parameters:**
- **model**: `gpt-3.5-turbo` (fast, cheap) or `gpt-4` (smart, expensive)
- **temperature**: 
  - `0.0` = Deterministic, consistent
  - `0.7` = Balanced creativity
  - `1.0` = Maximum randomness

---

### 3. Prompt Templates

**Why Templates?** Reuse prompt structures with different inputs.

#### Basic Template

```python
from langchain.prompts import ChatPromptTemplate

template = ChatPromptTemplate.from_template(
    "Explain {topic} in {style} terms"
)

# Use it
messages = template.format_messages(
    topic="quantum computing",
    style="simple"
)
```

#### System + Human Messages

```python
from langchain.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate
)

# Define AI's role
system_msg = SystemMessagePromptTemplate.from_template(
    "You are a {role}. Be {tone}."
)

# Define user input
human_msg = HumanMessagePromptTemplate.from_template(
    "{question}"
)

# Combine them
chat_prompt = ChatPromptTemplate.from_messages([
    system_msg,
    human_msg
])
```

**Variable Injection:**
- Use `{variable_name}` syntax
- Pass values as dictionary to `format_messages()`
- System messages set behavior, human messages provide input

---

### 4. LCEL Chains (The Magic!)

**LCEL = LangChain Expression Language**

The pipe operator (`|`) connects components:

```python
from langchain.schema.output_parser import StrOutputParser

# Build a chain
chain = prompt_template | chat_model | StrOutputParser()

# Use it
result = chain.invoke({"variable": "value"})
```

**How it works:**

```
Input Dict → Prompt Template → Chat Model → Output Parser → String
   ↓              ↓                ↓              ↓            ↓
{topic: "AI"}  Formatted msg   AIMessage obj   Extracts    "AI is..."
```

**Benefits:**
- ✅ Clean, readable syntax
- ✅ Easy to compose/modify
- ✅ Supports streaming
- ✅ Enables async operations

---

### 5. StrOutputParser

**Problem:** `chat_model.invoke()` returns `AIMessage` objects, not strings.

**Solution:** Use `StrOutputParser()` to extract clean text:

```python
# Without parser
response = chat_model.invoke("Hello")
print(response)  # AIMessage(content="Hi there!", ...)

# With parser
chain = prompt | chat_model | StrOutputParser()
response = chain.invoke({"input": "Hello"})
print(response)  # "Hi there!"  <-- Clean string!
```

---

## 🎮 How to Use

### Run Lessons (Learn Step-by-Step)

```bash
# Lesson 1: Basic model usage
python lesson1_basic_chat_model.py

# Lesson 2: Prompt templates
python lesson2_prompt_templates.py

# Lesson 3: LCEL chains
python lesson3_lcel_chains.py
```

### Run Main Project (Interactive Mode)

```bash
python multi_prompt_qa_system.py
```

**Example interaction:**
```
Your question: What is recursion in programming?
📊 Query Type: Technical
💬 Answer: Recursion is a programming technique...
```

### Run Tests

```bash
python test_qa_system.py
```

Tests 10+ questions across technical, conversational, and mixed categories.

---

## 🏗️ Architecture Deep Dive

### Multi-Prompt Q&A System Design

```
                    User Query
                        ↓
                ┌───────────────┐
                │  Classifier   │ ← Determines query type
                │     Chain     │
                └───────┬───────┘
                        ↓
                ┌───────────────┐
                │  Router       │
                └───┬───────┬───┘
                    ↓       ↓
            ┌───────────┐ ┌─────────────┐
            │ Technical │ │ Conversational│
            │   Chain   │ │    Chain      │
            └─────┬─────┘ └──────┬────────┘
                  ↓              ↓
                Response      Response
```

### The Three Chains

#### 1. Classifier Chain
**Purpose:** Determine if query is technical or conversational

```python
classifier_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(
        "Classify as TECHNICAL or CONVERSATIONAL..."
    ),
    HumanMessagePromptTemplate.from_template("{query}")
])

classifier_chain = classifier_prompt | model | StrOutputParser()
```

#### 2. Technical Chain
**Purpose:** Handle coding/technical questions

**System Prompt Strategy:**
- Emphasize precision and accuracy
- Request code examples
- Use technical terminology
- Structured formatting

#### 3. Conversational Chain
**Purpose:** Handle general/personal questions

**System Prompt Strategy:**
- Warm, friendly tone
- Empathy and understanding
- Natural language
- Supportive advice

### Why This Works

Different query types need different response styles:

| Query Type | System Prompt Focus | Example |
|-----------|-------------------|---------|
| **Technical** | Precision, code, terminology | "Use list comprehensions for better performance" |
| **Conversational** | Empathy, warmth, relatability | "I understand learning can feel overwhelming..." |

---

## 🚀 Advanced Topics

### Customization Ideas

#### 1. Add More Chain Types

```python
# Add a creative writing chain
creative_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writer. Be imaginative and poetic."),
    ("human", "{query}")
])

self.creative_chain = creative_prompt | self.chat_model | self.output_parser
```

#### 2. Adjust Temperature by Query Type

```python
# Technical queries: Lower temperature (more deterministic)
self.technical_model = ChatOpenAI(temperature=0.3, ...)

# Creative queries: Higher temperature (more creative)
self.creative_model = ChatOpenAI(temperature=0.9, ...)
```

#### 3. Add Memory/Context

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory()
# Store previous exchanges for context-aware responses
```

#### 4. Implement Streaming

```python
# Stream responses token-by-token
for chunk in chain.stream({"query": "..."}):
    print(chunk, end="", flush=True)
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. "OPENAI_API_KEY not found"

**Cause:** `.env` file not created or key not set

**Fix:**
```bash
# Create .env file
copy .env.example .env

# Edit .env and add: OPENAI_API_KEY=sk-...
```

#### 2. "Module not found" errors

**Cause:** Dependencies not installed

**Fix:**
```bash
pip install -r requirements.txt
```

#### 3. "API key invalid"

**Cause:** Incorrect or expired API key

**Fix:**
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Generate new key
3. Update `.env` file

#### 4. Slow responses

**Cause:** Using gpt-4 or slow internet

**Fix:**
```python
# Switch to faster model
chat_model = ChatOpenAI(model="gpt-3.5-turbo", ...)
```

---

## 📖 Key Takeaways

### You've Learned:

1. ✅ **Environment Setup** - Virtual environments, pip, .env files
2. ✅ **API Integration** - Secure key management, model initialization
3. ✅ **Prompt Engineering** - Templates, system/human messages, variables
4. ✅ **LCEL Chains** - Pipe operator, chain composition, output parsing
5. ✅ **System Design** - Query classification, routing, specialized handlers

### Next Steps:

1. **Experiment** - Modify prompts, add new chains, test edge cases
2. **Build** - Create your own specialized Q&A systems
3. **Learn More** - Explore LangChain docs: [python.langchain.com](https://python.langchain.com)
4. **Scale Up** - Add databases, vector stores, agents

---

## 🙏 Congratulations!

You've built a production-quality multi-prompt Q&A system and mastered fundamental LangChain concepts. You're now ready to build more complex AI applications!

**Happy Learning! 🚀**

---

## 📚 Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [LCEL Documentation](https://python.langchain.com/docs/expression_language/)

---

*Created as an educational project to master LangChain fundamentals*
