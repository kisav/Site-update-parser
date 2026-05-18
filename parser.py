import requests
from time import sleep
from dotenv import load_dotenv
import os
import hashlib
from telegram_utils import send_message

load_dotenv()  

URL = os.getenv("URL")
if URL is None:
    raise ValueError("Переменная URL не найдена в окружении")

def parse(URL):
    with open("response_hash.txt") as f:
        previous_response = f.read()

    if not previous_response:
        previous_response = hashlib.sha256(requests.get(URL).text.encode()).hexdigest()


    response = requests.get(url=URL)
    data2 = hashlib.sha256(response.text.encode()).hexdigest()
    if previous_response != data2:
        with open("response_hash.txt", "w") as f:
            f.write(data2)
        send_message("ПОЯВИЛАСЬ ЧЕТА НА САЙТЕ АТВЕТЬ")
    else:
        previous_response = data2
    
