import os
import requests

from dotenv import load_dotenv

load_dotenv()


API_KEY = os.getenv(
    "LOA_API_KEY"
)


headers = {
    "Authorization": API_KEY
}


character = input(
    "캐릭명: "
)


url = (
    f"https://developer-lostark.game.onstove.com"
    f"/armories/characters/{character}/profiles"
)


response = requests.get(
    url,
    headers=headers
)


print("상태코드:", response.status_code)
print(response.text)