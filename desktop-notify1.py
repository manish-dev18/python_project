import win32com.client as wincom
from win11toast import toast
import threading
import time

def remind_me():
    message = "Hey Lucifer, time to hydrate."
    # Speak in a background thread
    speaker = wincom.Dispatch("SAPI.SpVoice")
    threading.Thread(target=speaker.Speak, args=[message]).start()
    # Show toast
    toast('Water Reminder', message)

# Run every 30 minutes (1800 seconds)
while True:
    remind_me()
    time.sleep(1800)