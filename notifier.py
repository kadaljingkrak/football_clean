import requests

BOT_TOKEN = "8610426876:AAFR6ao2fsCEdf2xSnMD41jI20N9FpU1UYA"
CHAT_ID = "1259799256"

def send_telegram(message):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, data=payload)