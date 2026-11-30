import os, requests, glob
from datetime import datetime, timezone
BOT_TOKEN = os.environ.get("BOT_TOKEN")
GROQ_KEY = os.environ.get("GROQ_KEY")
CHANNEL_ID = os.environ.get("CHANNEL_ID", "@hemaura_official")

def make_caption():
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_KEY}"},
            json={"model": "llama-3.3-70b-versatile",
                  "messages": [{"role": "user", "content": "Hemaura Ayurvedic natural product ke liye Telegram ke liye 1 viral caption banao Hinglish me, 2 line, emojis, 5 hashtags. Claim ya lab tested word mat use karna. Sirf caption do."}]},
            timeout=30)
        return r.json()["choices"][0]["message"]["content"]
    except:
        return "Hemaura ka Natural Ayurvedic Powder ✨\n\nTraditionally used for natural hair care.\n\n#Hemaura #Ayurvedic #Natural #HairCare #Organic"

files = sorted(glob.glob("*.mp4") + glob.glob("*.jpg") + glob.glob("*.png"))
if not files:
    print("Koi video nahi mili")
    exit()

now = datetime.now(timezone.utc)
day = now.timetuple().tm_yday
is_morning = now.hour < 9
index = (day * 2 + (0 if is_morning else 1)) % len(files)
path = files[index]
print(f"Aaj {day} din, index {index}, post kar raha hu: {path}")
caption = make_caption()
is_video = path.lower().endswith((".mp4", ".mov", ".mkv"))
url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendVideo" if is_video else f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
key = "video" if is_video else "photo"
with open(path, "rb") as f:
    r = requests.post(url, data={"chat_id": CHANNEL_ID, "caption": caption}, files={key: f}, timeout=300)
print(r.text)
print("Ho gaya")
