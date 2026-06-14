import random
import time
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("THINGSPEAK_API_KEY")

print("🚀 Running realistic IoT simulator...")

while True:

    # 🔥 More realistic pollution spikes
    gas = random.randint(500, 5000)
    temp = random.randint(20, 45)
    hum = random.randint(30, 90)

    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={gas}&field2={temp}&field3={hum}"

    requests.get(url)

    print(f"Sent → Gas:{gas}, Temp:{temp}, Hum:{hum}")

    time.sleep(15)