import os
import base64
import requests
import xml.etree.ElementTree as ET
from dotenv import load_dotenv
from groq import Groq

# Api key load
load_dotenv(override=True)
GROQ_KEY = os.getenv("GROQ_API_KEY")

# function to get live news (saved for 5 mins)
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
