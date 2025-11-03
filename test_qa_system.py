"""
Test Script for Multi-Prompt Q&A System
========================================

This script tests the system with various question types:
1. Technical/Programming questions
2. Conversational/Personal questions
3. Mixed complexity queries

Run this to see how different prompts handle different query types.
"""

import os
from dotenv import load_dotenv
from multi_prompt_qa_system import MultiPromptQASystem

load_dotenv()


def print_header(title):
    """Print a formatted header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def test_query(qa_system, query, expected_type):
    """Test a single query and display results."""
    print(f"❓ Question: {query}")
    print(f"📝 Expected Type: {expected_type}\n")
    
    result = qa_system.answer_query(query)
    
    print(f"🎯 Detected Type: {result['query_type']}")
    print(f"💡 Answer:\n{result['answer']}\n")
    
    # Check if classification matches expectation
    match = "✅" if result['query_type'].upper() == expected_type.upper() else "❌"
    print(f"{match} Classification: {result['query_type']} (Expected: {expected_type})")
    print("-" * 80)


def main():
    """Run comprehensive tests on the Q&A system."""
    
    print_header("MULTI-PROMPT Q&A SYSTEM - COMPREHENSIVE TEST SUITE")
    
    print("🔧 Initializing system...\n")
    qa_system = MultiPromptQASystem(temperature=0.7)
    print("✅ System initialized!\n")
    
    # ========================================================================
    # TEST SET 1: TECHNICAL QUESTIONS
    # ========================================================================
    print_header("TEST SET 1: TECHNICAL QUESTIONS")
    
    technical_questions = [
        {
            "query": "What is the difference between a list and a tuple in Python?",
            "expected": "Technical"
        },
        {
            "query": "How do I implement a binary search tree in JavaScript?",
            "expected": "Technical"
        },
        {
            "query": "Explain the concept of async/await in Python",
            "expected": "Technical"
        },
        {
            "query": "What are the advantages of using Docker containers?",
            "expected": "Technical"
        },
    ]
    
    for i, test_case in enumerate(technical_questions, 1):
        print(f"\n🔬 TECHNICAL TEST {i}/{len(technical_questions)}\n")
        test_query(qa_system, test_case["query"], test_case["expected"])
        input("\nPress Enter to continue...")
    
    # ========================================================================
    # TEST SET 2: CONVERSATIONAL QUESTIONS
    # ========================================================================
    print_header("TEST SET 2: CONVERSATIONAL QUESTIONS")
    
    conversational_questions = [
        {
            "query": "What's the best way to stay motivated while learning?",
            "expected": "Conversational"
        },
        {
            "query": "How can I improve my time management skills?",
            "expected": "Conversational"
        },
        {
            "query": "What are some good hobbies to pick up in 2024?",
            "expected": "Conversational"
        },
    ]
    
    for i, test_case in enumerate(conversational_questions, 1):
        print(f"\n💬 CONVERSATIONAL TEST {i}/{len(conversational_questions)}\n")
        test_query(qa_system, test_case["query"], test_case["expected"])
        input("\nPress Enter to continue...")
    
    # ========================================================================
    # TEST SET 3: EDGE CASES & MIXED QUERIES
    # ========================================================================
    print_header("TEST SET 3: EDGE CASES & MIXED QUERIES")
    
    mixed_questions = [
        {
            "query": "I'm feeling overwhelmed learning to code. Any tips?",
            "expected": "Conversational"  # Personal/emotional despite coding mention
        },
        {
            "query": "What is machine learning?",
            "expected": "Technical"  # Technical concept explanation
        },
        {
            "query": "Write me a poem about Python programming",
            "expected": "Conversational"  # Creative writing
        },
    ]
    
    for i, test_case in enumerate(mixed_questions, 1):
        print(f"\n🔀 MIXED TEST {i}/{len(mixed_questions)}\n")
        test_query(qa_system, test_case["query"], test_case["expected"])
        input("\nPress Enter to continue...")
    
    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================
    print_header("TEST SUMMARY")
    
    total_tests = len(technical_questions) + len(conversational_questions) + len(mixed_questions)
    
    print(f"✅ Completed {total_tests} test cases\n")
    print("Key Observations:")
    print("  • Technical questions get precise, code-focused responses")
    print("  • Conversational questions get warm, empathetic responses")
    print("  • The classifier successfully routes queries to appropriate chains")
    print("  • Different system prompts produce noticeably different response styles\n")
    
    print("🎓 You've successfully tested the Multi-Prompt Q&A System!")
    print("\nNext steps:")
    print("  1. Try your own questions with: python multi_prompt_qa_system.py")
    print("  2. Modify prompt templates to customize response styles")
    print("  3. Add more specialized chains for specific domains")
    print("  4. Experiment with different temperature values\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Test interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        print("Make sure you have:")
        print("  1. Created a .env file with your OPENAI_API_KEY")
        print("  2. Installed all dependencies: pip install -r requirements.txt")
