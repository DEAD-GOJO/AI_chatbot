import os
import streamlit as st
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

st.set_page_config(
    page_title="AI ChatBot - Powered by Gemini",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 0;
    }
    
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    
    h1 {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0;
    }
    
    .stCaptionContainer p {
        color: #a0aec0;
        font-size: 1rem;
    }
    
    div[data-testid="stChatMessageContent"] {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    
    div[data-testid="stChatMessageContent"] p {
        color: #e2e8f0;
        line-height: 1.7;
        font-size: 1rem;
    }
    
    .stChatInput {
        background-color: transparent;
    }
    
    .stChatInput > div {
        background-color: rgba(255, 255, 255, 0.08);
        border: 2px solid rgba(102, 126, 234, 0.3);
        border-radius: 16px;
        backdrop-filter: blur(10px);
    }
    
    .stChatInput input {
        color: white;
        font-size: 1rem;
    }
    
    .stChatInput input::placeholder {
        color: #718096;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
    }
    
    .welcome-container {
        text-align: center;
        padding: 3rem 2rem;
        margin-top: 2rem;
    }
    
    .welcome-title {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    
    .welcome-subtitle {
        color: #a0aec0;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    .example-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem;
        cursor: pointer;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .example-card:hover {
        background: rgba(102, 126, 234, 0.1);
        border-color: rgba(102, 126, 234, 0.3);
        transform: translateY(-2px);
    }
    
    .example-icon {
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }
    
    .example-text {
        color: #e2e8f0;
        font-size: 0.9rem;
    }
    
    div[data-testid="stMarkdownContainer"] code {
        background-color: rgba(0, 0, 0, 0.3);
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        color: #7dd3fc;
    }
    
    .stMarkdown pre {
        background-color: rgba(0, 0, 0, 0.3);
        border-radius: 8px;
        padding: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    [data-testid="stChatMessage"] {
        margin-bottom: 1rem;
    }
    
    .stSidebar [data-testid="stMarkdownContainer"] p {
        color: #cbd5e0;
    }
    
    .stSidebar h3 {
        color: #e2e8f0;
        font-weight: 600;
    }
    
    div[data-testid="stInfo"] {
        background-color: rgba(102, 126, 234, 0.1);
        border-left: 4px solid #667eea;
        color: #e2e8f0;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 AI ChatBot")
st.caption("✨ Powered by Google Gemini AI - Your intelligent assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("### 💬 Chat Controls")
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    
    st.markdown("### ℹ️ About")
    st.info("This chatbot uses Google's advanced Gemini AI to provide intelligent, context-aware responses to your questions.")
    
    st.markdown("### 🎯 Capabilities")
    st.markdown("""
    - 💡 Answer questions on any topic
    - 📝 Help with writing and editing
    - 💻 Assist with coding problems
    - 🧮 Solve math and logic puzzles
    - 🌍 Provide information and explanations
    - 🎨 Brainstorm creative ideas
    """)
    
    st.markdown("---")
    
    st.markdown("### 📊 Session Info")
    st.markdown(f"**Messages:** {len(st.session_state.messages)}")
    st.markdown(f"**Model:** Gemini 2.5 Flash")

if len(st.session_state.messages) == 0:
    st.markdown("""
        <div class="welcome-container">
            <div class="welcome-title">👋 Welcome to AI ChatBot</div>
            <div class="welcome-subtitle">Start a conversation by typing a message below</div>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="example-card">
                <div class="example-icon">💡</div>
                <div class="example-text">Explain complex topics in simple terms</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="example-card">
                <div class="example-icon">💻</div>
                <div class="example-text">Help with coding and debugging</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="example-card">
                <div class="example-icon">✍️</div>
                <div class="example-text">Write and edit content</div>
            </div>
        """, unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

if prompt := st.chat_input("💭 Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            with st.spinner("🧠 Thinking..."):
                conversation_history = []
                for msg in st.session_state.messages:
                    role = "user" if msg["role"] == "user" else "model"
                    conversation_history.append(
                        types.Content(
                            role=role,
                            parts=[types.Part(text=msg["content"])]
                        )
                    )
                
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=conversation_history,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                    )
                )
                
                if response.text:
                    full_response = response.text
                    message_placeholder.markdown(full_response)
                else:
                    full_response = "I apologize, but I couldn't generate a response. Please try again."
                    message_placeholder.markdown(full_response)
                    
        except Exception as e:
            full_response = f"⚠️ An error occurred: {str(e)}\n\nPlease try again or rephrase your question."
            message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
