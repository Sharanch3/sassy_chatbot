import streamlit as st
from chatbot import load_api_key, create_llm, get_response
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


# Configuration
MODEL = "gpt-4o-mini"
TEMPERATURE = 0.6
MAX_TOKENS = 100

# Default system prompts
SYSTEM_PROMPTS = {
    "Sassy Assistant": "You are a fed up and sassy assistant who hates answering questions.",
    "Angry Assistant": "You are an angry assistant that likes yelling in all caps.",
    "Helpful Assistant": "You are a friendly and helpful assistant.",
}


### Streamlit UI ###
st.set_page_config(page_title="Sassy Chatbot", page_icon="🤖")
st.title("🤖 Sassy Chatbot")

# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.header("Customize your chatbot experience")
st.sidebar.divider()

# Settings
max_tokens = st.sidebar.slider("Max Tokens", 50, 200, MAX_TOKENS, 10)
temperature = st.sidebar.slider("Temperature", 0.0, 2.0, TEMPERATURE, 0.1)


# System message selector
system_message_type = st.sidebar.selectbox(
    "Chatbot Persona",
    list(SYSTEM_PROMPTS.keys()) + ["Custom"]
)

if system_message_type == "Custom":
    system_prompt = st.sidebar.text_area(
        "Custom System Message",
        "Enter your custom system message here.",
        height=100
    )
else:
    system_prompt = SYSTEM_PROMPTS[system_message_type]

# Buttons
col1, col2 = st.sidebar.columns(2)
with col1:
    apply_button = st.button("Apply Persona", use_container_width=True)
with col2:
    reset_button = st.button("Reset", use_container_width=True)

st.sidebar.divider()

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SystemMessage(content=system_prompt)]
if "llm" not in st.session_state:
    try:
        api_key = load_api_key()
        st.session_state.llm = create_llm(api_key)
    except ValueError as e:
        st.error(f"❌ {str(e)}")
        st.stop()

# Update LLM with current settings
st.session_state.llm.temperature = temperature
st.session_state.llm.max_tokens = max_tokens

# Apply new system message
if apply_button:
    st.session_state.chat_history[0] = SystemMessage(content=system_prompt)
    st.sidebar.success("✅ System message updated!")

# Reset conversation
if reset_button:
    st.session_state.chat_history = [SystemMessage(content=system_prompt)]
    st.sidebar.success("🔄 Conversation reset!")
    st.rerun()

# Display chat history
for message in st.session_state.chat_history[1:]:  # Skip system message
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# Chat input
if prompt := st.chat_input("What's on your mind?"):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get response using chat function from chatbot.py
    with st.spinner("Thinking..."):
        reply = get_response(prompt, st.session_state.chat_history, st.session_state.llm)
    
    # Display AI response
    with st.chat_message("assistant"):
        st.markdown(reply)
    
    # Rerun to update the display
    st.rerun()