
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


load_dotenv(Path(__file__).resolve().parents[3] / ".env")

ACCESS_TOKEN = os.environ["WHATSAPP_ACCESS_TOKEN"]
PHONE_NUMBER_ID = os.environ["WHATSAPP_PHONE_NUMBER_ID"]
API_VERSION = os.environ["WHATSAPP_API_VERSION"]

API_URL = (
    f"https://graph.facebook.com/"
    f"{API_VERSION}/{PHONE_NUMBER_ID}/messages"
)


def send_message(recipient: str, message: str) -> dict:

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": recipient,
        "type": "text",
        "text": {
            "body": message
        }
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=30
    )

    if not response.ok:
        raise RuntimeError(
            f"WhatsApp API error: {response.text}"
        )

    return response.json()


if __name__ == "__main__":

    recipient = os.environ["WHATSAPP_TEST_RECIPIENT"]

    result = send_message(
        recipient,
        "Bonjour ! Je suis ChatGIB, votre assistant intelligent."
    )

    print(result)
