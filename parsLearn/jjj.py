import requests

bot_token = "8819100032:AAGmVAfqMg4q_lgUT_2S4_DLHb0EnO_IPBY"
chat_id = "5133830321"
url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

data_message = {
    "chat_id": chat_id,
    "text": "Пішов нахуй"
}

requests.post(url, data=data_message)