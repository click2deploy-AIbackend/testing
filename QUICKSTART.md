# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Install Python (if needed)

Download Python 3.8+ from [python.org](https://www.python.org/downloads/)

## Step 2: Create Virtual Environment

```powershell
# In your project directory (E:\ai_agent)
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1
```

## Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

## Step 4: Set Up API Key

1. **Get your OpenAI API key:**
   - Go to https://platform.openai.com/api-keys
   - Create a new secret key
   - Copy it!

2. **Create `.env` file:**
   ```powershell
   copy .env.example .env
   ```

3. **Edit `.env` and paste your key:**
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

## Step 5: Test Your Setup

```powershell
python lesson1_basic_chat_model.py
```

If you see a response about LangChain, you're ready! ✅

---

## Learning Path

### Beginner (Start Here!)

Run these lessons in order:

```powershell
# 1. Learn model basics
python lesson1_basic_chat_model.py

# 2. Learn prompt templates
python lesson2_prompt_templates.py

# 3. Learn LCEL chains
python lesson3_lcel_chains.py
```

### Intermediate (Main Project)

```powershell
# Run the interactive Q&A system
python multi_prompt_qa_system.py
```

Try asking:
- **Technical:** "What is a dictionary in Python?"
- **Conversational:** "How can I stay motivated?"

### Advanced (Testing & Customization)

```powershell
# Run comprehensive tests
python test_qa_system.py
```

Then modify the code:
- Change prompt templates in `multi_prompt_qa_system.py`
- Adjust temperature values
- Add new chain types

---

## Common Issues

### "Module not found" error
```powershell
pip install -r requirements.txt
```

### "API key not found" error
Make sure `.env` file exists and contains your key:
```
OPENAI_API_KEY=sk-...
```

### Virtual environment not activating
**Windows PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

---

## What's Next?

1. ✅ **Master the basics** - Complete all 3 lessons
2. ✅ **Use the system** - Try the interactive Q&A
3. ✅ **Customize it** - Modify prompts and chains
4. ✅ **Build your own** - Create new LangChain applications!

---

**Need help?** Check the full `README.md` for detailed explanations!
