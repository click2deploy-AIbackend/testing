"""
MAIN PROJECT: Multi-Prompt Q&A System
======================================

This application demonstrates:
1. Query type detection (technical vs conversational)
2. Different prompt templates for different query types
3. LCEL chains with proper formatting
4. Clean output using StrOutputParser

The system analyzes incoming questions and routes them to appropriate
prompt templates for optimal responses.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain.schema.output_parser import StrOutputParser

# Load environment variables
load_dotenv()


class MultiPromptQASystem:
    """
    A Q&A system that uses different prompt templates based on query type.
    
    Attributes:
        chat_model: The OpenAI chat model instance
        technical_chain: Chain for technical/coding questions
        conversational_chain: Chain for general conversational queries
        classifier_chain: Chain to classify the query type
    """
    
    def __init__(self, model_name="gpt-3.5-turbo", temperature=0.7):
        """
        Initialize the Multi-Prompt Q&A System.
        
        Args:
            model_name: OpenAI model to use (default: gpt-3.5-turbo)
            temperature: Model temperature for response randomness (default: 0.7)
        """
        api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables!")
        
        # Initialize the chat model
        self.chat_model = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            api_key=api_key
        )
        
        # Initialize output parser
        self.output_parser = StrOutputParser()
        
        # Build the chains
        self._build_chains()
    
    def _build_chains(self):
        """Build all the prompt chains for different query types."""
        
        # === CHAIN 1: Query Classifier ===
        # This chain determines if a query is technical or conversational
        classifier_prompt = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template(
                """You are a query classifier. Analyze the user's question and determine if it is:
                - TECHNICAL: Questions about programming, coding, algorithms, data structures, 
                  software development, debugging, or technical concepts.
                - CONVERSATIONAL: General questions, personal advice, casual chat, opinions,
                  creative writing, or non-technical topics.
                
                Respond with only one word: either "TECHNICAL" or "CONVERSATIONAL"."""
            ),
            HumanMessagePromptTemplate.from_template("{query}")
        ])
        
        self.classifier_chain = classifier_prompt | self.chat_model | self.output_parser
        
        # === CHAIN 2: Technical Query Handler ===
        # Optimized for coding and technical questions
        technical_prompt = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template(
                """You are an expert software engineer and computer science tutor.
                
Your responses should:
- Be precise and technically accurate
- Include code examples when relevant
- Explain concepts clearly with proper terminology
- Provide best practices and common pitfalls
- Use structured formatting (bullet points, code blocks)

Keep responses concise but thorough."""
            ),
            HumanMessagePromptTemplate.from_template("{query}")
        ])
        
        self.technical_chain = technical_prompt | self.chat_model | self.output_parser
        
        # === CHAIN 3: Conversational Query Handler ===
        # Optimized for general, friendly conversation
        conversational_prompt = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template(
                """You are a friendly and helpful AI assistant.
                
Your responses should:
- Be warm, engaging, and conversational
- Show empathy and understanding
- Provide thoughtful advice and insights
- Use natural, casual language
- Be encouraging and supportive

Keep responses conversational and personable."""
            ),
            HumanMessagePromptTemplate.from_template("{query}")
        ])
        
        self.conversational_chain = conversational_prompt | self.chat_model | self.output_parser
    
    def classify_query(self, query: str) -> str:
        """
        Classify a query as either TECHNICAL or CONVERSATIONAL.
        
        Args:
            query: The user's question
            
        Returns:
            String: Either "TECHNICAL" or "CONVERSATIONAL"
        """
        classification = self.classifier_chain.invoke({"query": query})
        return classification.strip().upper()
    
    def answer_query(self, query: str, show_classification=True) -> dict:
        """
        Answer a query using the appropriate prompt template.
        
        Args:
            query: The user's question
            show_classification: Whether to show query type in output
            
        Returns:
            Dictionary with query_type and answer
        """
        # Classify the query
        query_type = self.classify_query(query)
        
        # Route to appropriate chain
        if "TECHNICAL" in query_type:
            answer = self.technical_chain.invoke({"query": query})
            chain_used = "Technical"
        else:
            answer = self.conversational_chain.invoke({"query": query})
            chain_used = "Conversational"
        
        return {
            "query_type": chain_used,
            "answer": answer
        }
    
    def interactive_mode(self):
        """Run the system in interactive mode."""
        print("\n" + "="*70)
        print("🤖 Multi-Prompt Q&A System")
        print("="*70)
        print("Ask me anything! I'll route your question to the best prompt template.")
        print("Type 'quit' or 'exit' to stop.\n")
        
        while True:
            try:
                query = input("Your question: ").strip()
                
                if query.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Goodbye!")
                    break
                
                if not query:
                    print("Please enter a question.\n")
                    continue
                
                print("\n⏳ Processing...\n")
                
                result = self.answer_query(query)
                
                print(f"📊 Query Type: {result['query_type']}")
                print(f"💬 Answer:\n{result['answer']}\n")
                print("-" * 70 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")


def main():
    """Main function to demonstrate the Multi-Prompt Q&A System."""
    
    print("\n" + "="*70)
    print("MULTI-PROMPT Q&A SYSTEM - DEMONSTRATION")
    print("="*70 + "\n")
    
    # Initialize the system
    print("🔧 Initializing system...")
    qa_system = MultiPromptQASystem()
    print("✅ System ready!\n")
    
    # Run in interactive mode
    qa_system.interactive_mode()


if __name__ == "__main__":
    main()
