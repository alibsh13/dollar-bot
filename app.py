import os
import requests
from flask import Flask
from threading import Thread
import time

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def get_usdt_price():
    try:
        url = "https://api.nobitex.ir/market/stats"
        response = requests.get(url)
        data = response.json()
        price = data["stats"]["usdt-irt"]["latest"]
        return price
    except:
        return None

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    requests.post(url, data=payload)

def price_loop():
    last_price = None
    while True:
        price = get_usdt_price()
        if price:
            message = f"""📊 وضعیت فعلی دلار (USDT نوبیتکس)

قیمت فعلی: {price} تومان

(نسخه اولیه ربات فعال است)"""
            send_message(message)
        time.sleep(1800)  # هر 30 دقیقه

@app.route("/")
def home():
    return "Dollar Bot is running"

if __name__ == "__main__":
    thread = Thread(target=price_loop)
    thread.start()
    app.run(host="0.0.0.0", port=10000)
