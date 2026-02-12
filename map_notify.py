import requests
from bs4 import BeautifulSoup
import time

# ===== SERVER CONFIG =====
SERVER_IP = "YOUR_SERVER_IP"
SERVER_PORT = "PORT"
SERVER_URL = f"https://www.gametracker.rs/server_info/{SERVER_IP}:{SERVER_PORT}/"

# ===== TELEGRAM CONFIG =====
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"
TG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

last_map = None

while True:
    try:
        r = requests.get(SERVER_URL, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        map_li = soup.find("li", class_="map")

        if map_li:
            map_name = map_li.find("span").text.strip()

            if map_name != last_map:
                message = f"🎮 Current map: {map_name}"
                requests.post(TG_URL, data={
                    "chat_id": CHAT_ID,
                    "text": message
                })
                last_map = map_name
                print("Sent:", map_name)
        else:
            print("Map not found")

    except Exception as e:
        print("Error:", e)

    time.sleep(30)
