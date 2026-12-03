import os
import base64
import requests
import xml.etree.ElementTree as ET
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Api key load
load_dotenv(override=True)
GROQ_KEY = os.getenv("GROQ_API_KEY")

# page setup
st.set_page_config(
    page_title="VibeAI",
    layout="wide",
    initial_sidebar_state="collapsed",)

# Background
st.markdown("""<style>
@import url('https://googleapis.com');

/* mobile screen ui */
@media (max-width: 768px) {
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;}

    [data-testid="stChatInput"] {
        bottom: 10px !important;
        z-index: 9999 !important;}}

/* for streamlit red box and id hide */
#MainMenu, footer, header {visibility: hidden !important;}
[data-testid="stToolbar"] {visibility: hidden !important;}
.viewerBadge_container__r5tak, .styles_viewerBadge__CvC9N {display: none !important;}
[class*="viewerBadge"] {display: none !important;}

/* dark gradient background  */
.stApp, [data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 20% 20%, #1E222B 0%, #14171D 55%, #0E1015 100%) !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #F1F5F9;
    overflow-x: hidden;}

/* make main container transparent so background shapes are visible */
[data-testid="stMain"], [data-testid="stAppViewBlockContainer"] {
    background: transparent !important;
    position: relative;
    z-index: 2;}

/* hide default streamlit menu, footer and sidebar */
#MainMenu, footer, [data-testid="stSidebar"] {
    visibility: hidden;
    display: none;}

/* make top header transparent */
[data-testid="stHeader"] {
    background: transparent !important;}

/* container for floating background shapes */
.bg-3d-scene {position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;}

/* glass look and shadow for 3d shapes */
.shape-3d {position: absolute;
    background: linear-gradient(145deg, rgba(59, 130, 246, 0.14), rgba(30, 41, 59, 0.25));
    border: 1px solid rgba(148, 163, 184, 0.14);
    box-shadow:
        12px 18px 32px rgba(0, 0, 0, 0.55),
        inset 3px 3px 10px rgba(255, 255, 255, 0.08),
        inset -4px -4px 12px rgba(15, 23, 42, 0.6);
    backdrop-filter: blur(4px);
    animation: float3d 12s ease-in-out infinite;}

/* size and position of 6 floating circles and boxes */
.circle-1 { width: 110px; height: 110px; border-radius: 50%; top: 16%; left: 8%; animation-delay: 0s; }
.box-1 { width: 85px; height: 85px; border-radius: 20px; top: 24%; right: 11%; transform: rotate(22deg); animation-delay: -3s; }
.circle-2 { width: 65px; height: 65px; border-radius: 50%; bottom: 22%; left: 14%; animation-delay: -5s; }
.box-2 { width: 120px; height: 120px; border-radius: 26px; bottom: 18%; right: 9%; transform: rotate(-18deg); animation-delay: -7s; }
.circle-3 { width: 48px; height: 48px; border-radius: 50%; top: 52%; left: 4%; animation-delay: -2s; }
.box-3 { width: 58px; height: 58px; border-radius: 14px; top: 62%; right: 22%; transform: rotate(35deg); animation-delay: -9s; }

/* up and down floating animation */
@keyframes float3d {
    0%, 100% { transform: translateY(0px) rotate(0deg); }
    50% { transform: translateY(-18px) rotate(8deg); }}

/* styling for VibeAI logo */
.brand-logo-wrap { display: inline-flex; align-items: baseline; margin-top: -12px; padding: 4px 8px; user-select: none; }
.logo-v { font-family: 'Alex Brush', cursive !important; font-size: 4.5rem !important; font-weight: 400 !important; color: #F8FAFC !important; line-height: 1 !important; margin-right: -4px; }
.logo-rest { font-family: 'Playfair Display', serif !important; font-size: 2.75rem !important; font-weight: 500 !important; color: #E2E8F0 !important; letter-spacing: -0.5px; line-height: 1 !important; }

/* normal text color */
label, p, span, div { color: #E2E8F0; }

/* styling for top right menu button and image upload box */
[data-testid="stPopover"] { display: flex; justify-content: flex-end; }
[data-testid="stPopover"] > button { background-color: rgba(20, 28, 44, 0.92) !important; border: 1px solid #2A4365 !important; color: #F8FAFC !important; font-size: 1.35rem !important; border-radius: 12px !important; padding: 6px 14px !important; }
[data-testid="stFileUploader"] section { background-color: #111622 !important; border: 1px dashed #3B82F6 !important; border-radius: 10px !important; padding: 8px !important; }
[data-testid="stFileUploader"] button { background: #1D4ED8 !important; color: #FFFFFF !important; border: none !important; }

/* hide default user and bot profile icons */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"],
[data-testid="stChatMessage"] > div:first-child:has(svg),
.stChatMessage [data-testid="stAvatar"] {
    display: none !important;
    width: 0 !important;
    height: 0 !important;}

/* glass card style for chat messages */
[data-testid="stChatMessage"] {
    background: rgba(22, 27, 38, 0.85) !important;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(59, 130, 246, 0.25) !important;
    border-radius: 16px !important;
    padding: 16px 22px !important;
    margin-bottom: 14px !important;}

/* text size inside chat messages */
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li {
    color: #F8FAFC !important;
    font-size: 1.05rem !important;
    line-height: 1.65 !important;}

/* styling for bottom message input box */
[data-testid="stBottom"], [data-testid="stBottom"] > div { background: transparent !important; }
[data-testid="stChatInput"] { max-width: 680px !important; margin: 0 auto 24px auto !important; background-color: rgba(20, 26, 38, 0.95) !important; border: 1.5px solid #2563EB !important; border-radius: 16px !important; padding: 8px 12px !important; }
[data-testid="stChatInput"] > div { background-color: transparent !important; }
[data-testid="stChatInput"] textarea { background-color: transparent !important; color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important; font-size: 1.15rem !important; font-weight: 600 !important; min-height: 52px !important; padding-top: 10px !important; }
[data-testid="stChatInput"] textarea::placeholder { color: #94A3B8 !important; -webkit-text-fill-color: #94A3B8 !important; font-weight: 500 !important; }
[data-testid="stChatInput"] button { background: #1E40AF !important; color: #FFFFFF !important; border-radius: 10px !important; }
</style>
<!-- html for background 3d shapes -->
<div class="bg-3d-scene">
    <div class="shape-3d circle-1"></div>
    <div class="shape-3d box-1"></div>
    <div class="shape-3d circle-2"></div>
    <div class="shape-3d box-2"></div>
    <div class="shape-3d circle-3"></div>
    <div class="shape-3d box-3"></div>
</div>
""", unsafe_allow_html=True)

# function to get live news (saved for 5 mins)
@st.cache_data(ttl=300)
def get_live_news():
    try:
        res = requests.get("https://google.com", timeout=6)
        root = ET.fromstring(res.content)
        headlines = []
        for item in root.findall(".//item")[:4]:
            title = item.find("title").text.split(" - ")[0].strip()
            headlines.append(f"- {title}")
        return "\n".join(headlines)
    except Exception:
        return ""
# function to get live weather
@st.cache_data(ttl=300)
def get_live_weather(city="Jaipur"):
    try:
        url = f"https://wttr.in{city}?format=%l:+%C,+Temperature:+%t,+Humidity:+%h,+Wind:+%w"
        res = requests.get(url, timeout=6)
        if res.status_code == 200 and "Unknown location" not in res.text:
            return res.text.strip()
    except Exception:
        pass
    return ""
# function for groq ai
@st.cache_data(ttl=600)
def ask_groq_text(user_prompt, extra_info):
    client = Groq(api_key=GROQ_KEY)
    system_msg = (
        "You are VibeAI, a helpful and professional assistant. "
        "Understand user spelling mistakes (like 'hyyyy' means 'hi') "
        "Always reply in the exact same language the user uses (English, Hindi, or Hinglish). "
        "Do not include any website URLs or links in your answer. "
        "If you genuinely do not know something, politely say you do not know.")
    
    final_prompt = f"{extra_info}\nUser Question: {user_prompt}".strip()

    active_models = ["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"]
    last_err = ""
    for m in active_models:
        try:
            res = client.chat.completions.create(
                model=m,
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": final_prompt}
                ],
                temperature=0.5,
                max_tokens=500)
            return res.choices[0].message.content.strip()
        except Exception as e:
            last_err = str(e)
            continue
    return f"API Limit/Error: {last_err}"
# function to analyze uploaded image using groq ai
def ask_groq_image(image_bytes, user_prompt):
    client = Groq(api_key=GROQ_KEY)
    img_b64 = base64.b64encode(image_bytes).decode("utf-8")
    instruction = (
        "You are VibeAI. Analyze this image clearly and answer the user's question. "
        "Reply in the exact same language as the question (English, Hindi, or Hinglish). "
        "Do not include any links.")
    res = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"{instruction}\nQuestion: {user_prompt}"},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                ]
            }
        ],
        temperature=0.4,
        max_tokens=500)
    return res.choices[0].message.content.strip()

# session setup to store chat history and used images
if "messages" not in st.session_state:
    st.session_state.messages = []
if "used_images" not in st.session_state:
    st.session_state.used_images = set()

# top header with logo on left and menu button on right
col_logo, _, col_menu = st.columns([3, 6.3, 0.7])

with col_logo:
    st.markdown(
        '<div class="brand-logo-wrap"><span class="logo-v">V</span><span class="logo-rest">ibeAI</span></div>',
        unsafe_allow_html=True,)

with col_menu:
    with st.popover("☰"):
        st.markdown("**Image Upload**")
        uploaded_file = st.file_uploader("Image Upload", type=["jpg", "jpeg", "png", "webp"], label_visibility="collapsed")
# check if user uploaded a new image and show preview
current_image = None
if uploaded_file is not None:
    file_id = f"{uploaded_file.name}_{uploaded_file.size}"
    if file_id not in st.session_state.used_images:
        current_image = uploaded_file.getvalue()
        st.image(current_image, width=200)

# center column for chat messages
_, chat_col, _ = st.columns([1, 2.2, 1])

with chat_col:
    if len(st.session_state.messages) == 0:
        with st.chat_message("assistant"):
            st.markdown("Hello. How may I assist you today?")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            if "image" in msg:
                st.image(msg["image"], width=220)
            st.markdown(msg["content"])

# bottom input box for typing message
prompt = st.chat_input("Type your message here...")

st.markdown(
    '<div style="position: fixed; bottom: 6px; left: 0; width: 100%; text-align: center; '
    'font-size: 0.78rem; color: #94A3B8; z-index: 9999; pointer-events: none;">'
    'VibeAI can make mistakes. Please verify important information.</div>',
    unsafe_allow_html=True,)

# handle user message when submitted
if prompt:
    user_msg = {"role": "user", "content": prompt}
    if current_image is not None:
        user_msg["image"] = current_image
        st.session_state.used_images.add(f"{uploaded_file.name}_{uploaded_file.size}")
    st.session_state.messages.append(user_msg)

    q = prompt.lower().strip()

    try:
        if current_image is not None:
            reply = ask_groq_image(current_image, prompt)
        else:
            extra_info = ""
            # fetch live news if user asks about news
            if any(w in q for w in ["news", "headlines", "khabar", "samachar"]):
                news_data = get_live_news()
                if news_data:
                    extra_info += f"\nLatest Live News Headlines:\n{news_data}\n"

            # fetch live weather if user asks about weather
            if any(w in q for w in ["weather", "temperature", "mausam", "mosam"]):
                weather_data = get_live_weather()
                if weather_data:
                    extra_info += f"\nCurrent Weather Info: {weather_data}\n"

            reply = ask_groq_text(prompt, extra_info)

    except Exception as e:
        reply = f"Error: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()

