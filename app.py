import streamlit as st
import requests
import os
from dotenv import load_dotenv
import logging
import random
from datetime import datetime

# --- Logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# --- Load GROQ API Key ---
load_dotenv()
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY not set")
    st.stop()

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

# --- Initialize caches ---
if "quote_cache" not in st.session_state:
    st.session_state["quote_cache"] = {}  # prompt-level cache to save API calls
if "user_history" not in st.session_state:
    st.session_state["user_history"] = []  # store last quotes for current session

# --- Quote generator ---
def generate_quote_llm(name=None, language="English"):
    """Generate motivational quote with randomness per user request."""
    
    # Add small random seed to prompt to make each request unique
    variation_seed = random.randint(0, 100000)
    
    if language == "Telugu":
        prompt = (
            f"Write a very short motivational New Year quote in Telugu. "
            f"Keep it 1 sentence, positive, complete, and friendly. "
            f"Make it unique variation {variation_seed}."
        )
    else:
        if name:
            prompt = (
                f"You are an expert on famous quotes.\n"
                f"User provides a famous personality's name: {name}.\n"
                "If you know a real quote by them related to motivation or inspiration, "
                "return it exactly. Otherwise, generate a short motivational New Year quote in their style. "
                "Make it 1–2 sentences, positive, friendly. "
                f"Make it unique variation {variation_seed}."
            )
        else:
            prompt = (
                f"Write a short inspirational New Year quote in English. "
                "Make it positive, friendly, and motivating. "
                f"Make it unique variation {variation_seed}."
            )

    # Cache key = language + name (without seed) → so multiple requests still call API
    cache_key = f"{name}_{language}" if name else f"anonymous_{language}"
    
    response_needed = True
    quote = None
    
    # If same prompt has cached quote, still generate new variant
    logging.info(f"Generating new quote for user request: {cache_key}")
    
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 300,
        "temperature": 0.8  # higher temp for variability
    }

    try:
        response = requests.post(GROQ_URL, headers=HEADERS, json=data)
        if response.ok:
            quote = response.json()["choices"][0]["message"]["content"].strip()
        else:
            logging.warning(f"GROQ API request failed: {response.status_code} {response.text}")
            quote = "Wishing you a joyful New Year!" if language=="English" else "నూతన సంవత్సరం శుభాకాంక్షలు!"
    except Exception as e:
        logging.error(f"Exception calling GROQ API: {e}")
        quote = "Wishing you a joyful New Year!" if language=="English" else "నూతన సంవత్సరం శుభాకాంక్షలు!"
    
    # Ensure quote is different from last few user quotes
    retry_count = 0
    while quote in st.session_state["user_history"][-3:] and retry_count < 2:
        logging.info("Duplicate quote detected, regenerating")
        variation_seed = random.randint(0, 100000)
        prompt += f" Variation {variation_seed}."
        data["messages"][0]["content"] = prompt
        response = requests.post(GROQ_URL, headers=HEADERS, json=data)
        if response.ok:
            quote = response.json()["choices"][0]["message"]["content"].strip()
        retry_count += 1
    
    # Store in user history
    st.session_state["user_history"].append(quote)
    
    return quote

# --- Streamlit UI ---
st.set_page_config(page_title="New Year Wishes 🎉", layout="centered")
st.title("🎉 New Year Wishes 🎉")

language = st.selectbox("🌐 Select Language / భాష", ["English", "Telugu"])

if language == "English":
    name = st.text_input("Enter a famous personality's name")
else:
    name = None

button_label = "Send Wish" if language=="English" else "శుభాకాంక్షలు పంపండి"

if st.button(button_label):
    quote = generate_quote_llm(name, language)
    wish = "Happy New Year" if language=="English" else "నూతన సంవత్సరం శుభాకాంక్షలు"
    
    if language == "English" and name:
        st.success(f"🎊 **{wish}** 🎊\n\n💬 *{quote}*")
    else:
        st.success(f"🎊 **{wish}!** 🎊\n\n💬 *{quote}*")
