import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- Page Configuration ---
st.set_page_config(page_title="YouTube AI Assistant", layout="wide")

# --- Agent Functions (Mock/Simple Implementation) ---
def generate_script(topic, video_type):
    # In a real app, this would call an LLM API (OpenAI/Anthropic/Gemini)
    return f"--- Script for {video_type} about '{topic}' ---\n\n[Intro]: Hook the audience...\n[Body]: Core content...\n[Outro]: CTA and summary..."

def generate_asset_prompts(script):
    # In a real app, this would use an LLM to extract scenes and create image/video prompts
    return [
        "Prompt 1: Wide shot of...",
        "Prompt 2: Close-up of...",
        "Prompt 3: Text overlay showing..."
    ]

# --- UI Interface ---
st.title("🎬 YouTube AI Content Agent")
st.markdown("Generate scripts and visual prompts for your next video.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter LLM API Key (Optional)", type="password")
    video_type = st.selectbox("Format", ["Shorts (9:16)", "Long-form (16:9)"])

topic = st.text_area("What is your video about?")

if st.button("Generate Content"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating..."):
            script = generate_script(topic, video_type)
            prompts = generate_asset_prompts(script)

            st.success("Content Generated!")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Script")
                st.text_area("Generated Script", script, height=400)
                st.download_button("Download Script", script, file_name="script.txt")

            with col2:
                st.subheader("Visual Asset Prompts")
                for i, prompt in enumerate(prompts):
                    st.write(f"**Scene {i+1}:**")
                    st.code(prompt, language="text")
