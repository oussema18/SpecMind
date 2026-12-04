import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

token = os.environ["WHATSAPP_ACCESS_TOKEN"]
waba_id = os.environ["WHATSAPP_BUSINESS_ACCOUNT_ID"]
version = os.environ["WHATSAPP_API_VERSION"]

url = f"https://graph.facebook.com/{version}/{waba_id}/subscribed_apps"

headers = {
    "Authorization": f"Bearer {token}"
}

# Subscribe ChatGIB
response = requests.post(url, headers=headers, timeout=30)

print("Subscription result:")
print(response.status_code)
print(response.json())

response.raise_for_status()

# Verify subscription
response = requests.get(url, headers=headers, timeout=30)

print("\nSubscribed applications:")
print(response.status_code)
print(response.json())