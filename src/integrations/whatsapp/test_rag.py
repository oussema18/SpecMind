
import os

from rag import answer_question
from .client import send_message


if __name__ == "__main__":

    recipient = os.environ["WHATSAPP_TEST_RECIPIENT"]

    query = input("Enter your question: ")

    result = answer_question(query)

    answer = result["answer"]

    send_message(recipient, answer)

    print("Message submitted to WhatsApp.")
