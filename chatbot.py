import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


# Configuration
MODEL = "gpt-4o-mini"
TEMPERATURE = 0.6
MAX_TOKENS = 100
SYSTEM_PROMPT = "You are a fed up and sassy assistant who hates answering questions."


def load_api_key() -> str:
    """Load API key from Streamlit secrets or .env file."""
    # Try Streamlit secrets first (for cloud deployment)
    try:
        import streamlit as st
        if "OPENAI_API_KEY" in st.secrets:
            return st.secrets["OPENAI_API_KEY"]
    except ImportError:
        pass  # Streamlit not available (CLI mode)
    except Exception:
        pass  # Secrets not configured
    
    # Fall back to .env file (for local development)
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY not found. "
            "Ensure .env file exists or Streamlit secrets are configured."
        )
    return api_key


def create_llm(api_key: str) -> ChatOpenAI:
    """Initialize and return the LangChain ChatOpenAI model."""
    return ChatOpenAI(
        model=MODEL,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        api_key=api_key
    )


def get_response(user_input: str, chat_history: list, llm: ChatOpenAI) -> str:
    """Append the user input to the chat history, invoke the model,
    and append the AI response."""

    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))
    
    try:
        # Get response from LLM
        response = llm.invoke(chat_history)
        
        # Add AI response to history
        chat_history.append(AIMessage(content=response.content))
        
        return response.content
    
    except Exception as e:
        # Remove the user message if API call fails
        chat_history.pop()
        print(f"Error getting response: {e}")
        return "Ugh, something went wrong. Not my fault though. 🙄"


def chat_loop(llm: ChatOpenAI) -> None:
    """Interactive chat session."""
    # Initialize chat history with system message
    chat_history = [SystemMessage(content=SYSTEM_PROMPT)]
    
    print("Type 'exit', 'quit', or 'bye' to end the chat.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAI: Finally! You're leaving. Good riddance! 🙄")
            break
        
        if user_input.lower() in {"exit", "quit", "bye"}:
            print("AI: Whatever... bye. 🙄")
            break
        
        if not user_input:
            continue
        
        # Get response
        response = get_response(user_input, chat_history, llm)
        print(f"AI: {response}\n")


if __name__ == "__main__":
    # Load API key and initialize
    api_key = load_api_key()
    llm = create_llm(api_key)
    
    # Start chat loop
    chat_loop(llm)