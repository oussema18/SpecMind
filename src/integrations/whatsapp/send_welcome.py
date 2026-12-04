from .client import send_message
from .messages import WELCOME_MESSAGE

if __name__ == "__main__":

    recipient = "491789689044"

    send_message(recipient, WELCOME_MESSAGE)

    print("Welcome message sent successfully.")