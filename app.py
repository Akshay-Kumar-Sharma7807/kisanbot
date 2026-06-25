import streamlit as st
import os
from ibm_watsonx_ai.foundation_models import Model
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ------------------------------------------------------------------------------
# 1. Setup & Configuration
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="KisanBot — AI Crop Advisory",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Default to environment variables
env_api_key = os.environ.get("WATSONX_API_KEY", "")
env_project_id = os.environ.get("WATSONX_PROJECT_ID", "")
env_url = os.environ.get("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")

# Granite Model we want to use (ensure this model is available in your WatsonX project)
MODEL_ID = "ibm/granite-13b-chat-v2"

# ------------------------------------------------------------------------------
# 2. Model Initialization Function
# ------------------------------------------------------------------------------
@st.cache_resource
def get_model(api_key, project_id, ibm_cloud_url):
    """Initializes and caches the watsonx.ai model connection."""
    if not api_key or not project_id:
        return None
        
    parameters = {
        GenParams.DECODING_METHOD: "greedy",
        GenParams.MAX_NEW_TOKENS: 500,
        GenParams.MIN_NEW_TOKENS: 1,
        GenParams.REPETITION_PENALTY: 1.1
    }
    
    try:
        model = Model(
            model_id=MODEL_ID,
            params=parameters,
            credentials={
                "url": ibm_cloud_url,
                "apikey": api_key
            },
            project_id=project_id
        )
        return model
    except Exception as e:
        st.error(f"Failed to initialize model: {e}")
        return None

# ------------------------------------------------------------------------------
# 3. App UI & Chat Interface
# ------------------------------------------------------------------------------

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("Enter your IBM watsonx.ai details here. You can get these from your Prompt Lab project.")
    
    user_api_key = st.text_input("WatsonX API Key", value=env_api_key, type="password")
    user_project_id = st.text_input("WatsonX Project ID", value=env_project_id)
    user_url = st.text_input("WatsonX URL", value=env_url)
    
    st.markdown("---")
    st.markdown("### 📚 How it works")
    st.markdown("1. Powered by **IBM Granite** models via watsonx.ai")
    st.markdown("2. Provides quick farming advice, crop suggestions, and weather insights.")
    st.markdown("3. Designed for accessibility in English and Hindi.")

# --- Main Interface ---
st.title("🌾 KisanBot — AI Crop Advisory")
st.markdown("**Your smart farming assistant. Ask questions about crops, pests, fertilizers, and more!**")

# Initialize chat history if not present
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am KisanBot. How can I help you with your farming needs today? \n\n(नमस्ते! मैं किसानबॉट हूँ। मैं आज आपकी खेती में कैसे मदद कर सकता हूँ?)"}
    ]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask your farming question (Hindi or English)..."):
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        if not user_api_key or not user_project_id:
            st.warning("⚠️ Please enter your WatsonX API Key and Project ID in the sidebar to get responses from IBM Granite.")
            st.stop()
            
        with st.spinner("KisanBot is thinking..."):
            model = get_model(user_api_key, user_project_id, user_url)
            
            if model:
                try:
                    # System prompt for KisanBot persona
                    system_prompt = (
                        "You are KisanBot, an expert AI Crop Advisory bot for farmers in India. "
                        "Provide helpful, accurate, localized, and concise farming advice. "
                        "You can understand and respond fluently in English and Hindi."
                    )
                    
                    # Build conversation context (System Prompt + Last 3 interactions)
                    formatted_prompt = f"System: {system_prompt}\n\n"
                    for msg in st.session_state.messages[-4:]: 
                        role_text = "User" if msg["role"] == "user" else "Assistant"
                        formatted_prompt += f"{role_text}: {msg['content']}\n"
                    
                    formatted_prompt += "Assistant:"
                    
                    # Call IBM Granite API
                    response_text = model.generate_text(prompt=formatted_prompt)
                    
                    # Clean up response if it echoes the prompt
                    response_text = response_text.strip()
                    
                    st.markdown(response_text)
                    
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response_text})
                    
                except Exception as e:
                    st.error(f"Error communicating with watsonx.ai API: {str(e)}")
            else:
                st.error("Could not load the WatsonX model. Please check your credentials.")
