import win32com.client as wincom

speaker = wincom.Dispatch("SAPI.SpVoice")  # The Speech object

'''
    # Why we create speech Object:
        Imagine you want to hire a voice actor to read something for you.

        You don't just shout into the void — you first contact the agency
        (Dispatch), hire the actor (SpVoice), and get their phone number 
        (the object). Only then can you call them up and say "read this" (.Speak()).
'''

list = ["Lucifer", "Aman", "Ravi", "Nitish", "Ritika", "Dipika", "Rohan", "Mohan"]
for l in list:
    speaker.Speak(f"Shoutout to {l}, Python text-to-speech test using win32com.client")
