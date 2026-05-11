import os
import requests

from dotenv import load_dotenv

load_dotenv()


API_KEY = os.getenv(
    "LOA_API_KEY"
)


def get_character_info(
    character_name
):

    headers = {
        "Authorization": API_KEY
    }

    url = (
        f"https://developer-lostark.game.onstove.com"
        f"/armories/characters/{character_name}/profiles"
    )

    response = requests.get(
        url,
        headers=headers
    )

    print("API 상태:", response.status_code)

    if response.status_code != 200:
        print(response.text)
        return None


    try:

        data = response.json()

        print("캐릭터:", data)

        return {
            "name": data.get(
                "CharacterName",
                "알수없음"
            ),

            "job": data.get(
                "CharacterClassName",
                "알수없음"
            ),

            "level": data.get(
                "ItemAvgLevel",
                "0"
            )
        }

    except Exception as e:

        print("파싱 실패:", e)

        return None