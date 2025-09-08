import pyttsx3
import time
import speech_recognition as sr

# Force Microsoft Zira


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty(
        'voice', 'HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_ZIRA_11.0')
    print(f"Assistant: {text}")
    engine.stop()
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("The speech recognition service is unavailable.")
        return ""

def respond(command):
    if "hello" in command:
         time.sleep(0.2)
         speak("Hello! How can I assist you today?")
    elif "your name" in command:
         time.sleep(0.2)
         speak("I'm Winston, your voice assistant.")
    elif "how are you" in command:
        time.sleep(0.2)
        speak("I'm doing great, thank you for asking.")
    elif "exit" in command or "bye" in command:
        time.sleep(0.2)
        speak("Goodbye! Have a great day.")
        return False
    else:
        time.sleep(0.2)
        speak("I'm still learning. Please try asking something else.")
    return True

def main():
    speak("Voice assistant activated. Say something.")
    while True:
        command = listen()
        if not command:
            continue
        if not respond(command):
            break

if __name__ == "__main__":
    main()
