import time
import requests
import RPi.GPIO as GPIO

BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False

print("Program is running. Waiting for button press...")

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone pressed the alert button!")

        url = f"https://api.telegram.org/bot8707302085:AAEoePULDbfD6i3cJRuLhthgZ2uk1_Uxjkk/sendMessage"
        data = {
            "chat_id": "8546834130",
            "text": "Someone pressed the alert button!"
        }

        response = requests.post(url, json=data)
        print(response.status_code)
        print(response.text)

        button_pressed = True

    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False

    time.sleep(0.1)
