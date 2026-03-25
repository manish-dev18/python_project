
import win32com.client as wincom
from win11toast import toast
import threading

def speak_text(text):
    speaker = wincom.Dispatch("SAPI.SpVoice")
    speaker.speak(text)


message = "Hey Lucifer, It\'s time to drink water..."

thread1 = threading.Thread(target= speak_text, args=(message,))  # In Python's threading module, 
                                                                 # the args parameter must be a tuple.

thread1.start()
toast('Hey Lucifer', 'It\'s time to drink water...')

