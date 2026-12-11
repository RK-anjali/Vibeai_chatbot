import json
from pathlib import Path
import os
import base64
from dotenv import load_dotenv
from groq import Groq

database = "data.json"
data=[]

try:
    if Path(database).exists():
        with open(database, "r", encoding="utf-8") as fs:
            content = fs.read().strip()
            if content:
               data = json.loads(content)
            else:
                print("file is empty")
    else:
        print("no file exist")
except Exception as err:
    print(f"an exception occured as {err}")

# Api key load
load_dotenv(override=True)
GROQ_KEY = os.getenv("GROQ_API_KEY")

# function for groq ai
def ask_groq_text(user_prompt):
    client = Groq(api_key=GROQ_KEY)
    system_msg = (
        "You are VibeAI, a helpful and professional assistant. "
        "Understand user spelling mistakes (like 'hyyyy' means 'hi') "
        "Always reply in the exact same language the user uses (English, Hindi, or Hinglish). "
        "Do not include any website URLs or links in your answer. "
        "If you genuinely do not know something, politely say you do not know.")

    final_prompt = f"-\nUser Question: {user_prompt}".strip()

    active_models = ["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"]
    last_err = ""
    for m in active_models:
        try:
            res = client.chat.completions.create(
                model=m,
                messages=[{"role": "system", "content": system_msg}] + data + [{"role": "user", "content": final_prompt}],
                temperature=0.5,
                max_tokens=500)
            reply= res.choices[0].message.content.strip()
            data.append({'role':'user','content': user_prompt})
            data.append({'role':'assistant','content':reply})
            with open(database, 'w') as fs:
                 json.dump(data, fs)
            return reply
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
