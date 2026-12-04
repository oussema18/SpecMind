
import os
import hmac
import hashlib
import logging
from pathlib import Path

from dotenv import load_dotenv
from fastapi import (
    APIRouter,
    Request,
    HTTPException,
    BackgroundTasks,
)
from fastapi.responses import PlainTextResponse

from rag import answer_question
from .client import send_message


load_dotenv(Path(__file__).resolve().parents[3] / ".env")

VERIFY_TOKEN = os.environ["WHATSAPP_VERIFY_TOKEN"]
APP_SECRET = os.environ["META_APP_SECRET"]
PHONE_NUMBER_ID = os.environ["WHATSAPP_PHONE_NUMBER_ID"]

ALLOWED_SENDERS = {
    os.environ["WHATSAPP_TEST_RECIPIENT"]
}

router = APIRouter()

logger = logging.getLogger(__name__)

processed_messages = set()


# Verify webhook registration with Meta
@router.get("/webhook")
def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if (
        mode == "subscribe"
        and token
        and hmac.compare_digest(token, VERIFY_TOKEN)
        and challenge is not None
    ):
        return PlainTextResponse(challenge)

    raise HTTPException(
        status_code=403,
        detail="Webhook verification failed"
    )


# Verify that the incoming request was signed by Meta
def verify_signature(body: bytes, signature: str) -> bool:

    expected_signature = "sha256=" + hmac.new(
        APP_SECRET.encode("utf-8"),
        body,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(
        expected_signature,
        signature
    )


# Process the question and send the generated answer
def process_message(sender: str, query: str):

    try:
        print(f"Received question: {query}")

        result = answer_question(query)

        answer = result["answer"]

        send_message(sender, answer)

        print("Answer submitted to WhatsApp successfully.")

    except Exception:
        logger.exception("Failed to process WhatsApp message")


# Receive incoming WhatsApp messages
@router.post("/webhook")
async def receive_message(
    request: Request,
    background_tasks: BackgroundTasks
):

    body = await request.body()

    signature = request.headers.get(
        "X-Hub-Signature-256", ""
    )

    if not verify_signature(body, signature):
        raise HTTPException(
            status_code=403,
            detail="Invalid webhook signature"
        )

    payload = await request.json()

    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):

            if change.get("field") != "messages":
                continue

            value = change.get("value", {})

            if (
                value.get("metadata", {}).get("phone_number_id")
                != PHONE_NUMBER_ID
            ):
                continue

            for message in value.get("messages", []):

                if message.get("type") != "text":
                    continue

                message_id = message["id"]
                sender = message["from"]
                query = message["text"]["body"].strip()


                if not query:
                    continue

                if message_id in processed_messages:
                    continue

                processed_messages.add(message_id)

                background_tasks.add_task(
                    process_message,
                    sender,
                    query
                )

    return {"status": "ok"}
