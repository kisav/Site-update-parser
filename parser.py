import requests
from time import sleep
from dotenv import load_dotenv
import os

load_dotenv()  

URL = os.getenv("URL")
if URL is None:
    raise ValueError("Переменная URL не найдена в окружении")

previous_response = requests.get(url=URL)

while True:
    data1 = previous_response.text
    response = requests.get(url=URL)
    data2 = response.text
    if data1 != data2:
        print("ПОЯВИЛАСЬ НОВОСТЬ НА САЙТЕ АТВЕТЬ")
    else:
        print("Check")
    previous_response = response
    sleep(2)