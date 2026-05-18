import requests
import hashlib
from telegram_utils import send_message


def parse(URL):
    with open("response_hash.txt") as f:
        previous_response = f.read()

    if not previous_response:
        previous_response = hashlib.sha256(requests.get(URL).text.encode()).hexdigest()
        with open("response_hash.txt", "w") as f:
            f.write(previous_response)

    response = requests.get(url=URL)
    data2 = hashlib.sha256(response.text.encode()).hexdigest()
    if previous_response != data2:
        with open("response_hash.txt", "w") as f:
            f.write(data2)
        return "ПОЯВИЛАСЬ ЧЕТА НА САЙТЕ АТВЕТЬ СРОЧНО"
    else:
        previous_response = data2
    
