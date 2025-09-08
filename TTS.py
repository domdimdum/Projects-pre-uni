import pyttsx3

text = "Hello, my name is Winston. Your personal AI assistant."

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 200)  # Set speech rate
    engine.setProperty('volume', 1)  # Set volume level (0.0
    engine.say(text)
    engine.runAndWait()

speak(text)