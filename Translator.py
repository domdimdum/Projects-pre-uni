import speech_recognition as sr
import whisper
import os
import pyttsx3
import time
from deep_translator import GoogleTranslator

whisper_model = whisper.load_model("base")
languages = ['zh-TW']  # Traditional Chinese

engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
engine.setProperty('voice', r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ZH-TW_HANHAN_11.0")

def speak(text):
    if not text:
        print("No text to speak.")
        return
    
    print(text)
    try:
        engine.say(text)
        engine.runAndWait()
        time.sleep(0.5)  #deal with pyttsx3 delay issues
    except Exception as e:
        print(f"[TTS Error]: {e}")

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        with open("temp_audio.wav", "wb") as f:
            f.write(audio.get_wav_data())
        result = whisper_model.transcribe("temp_audio.wav")
        text = result['text'].strip()
        print(f"\nYou said: {text}")
        return text
    except Exception as e:
        print(f"[STT Error]: {e}")
        return "I'm sorry, I didn't catch that."
    
def translate_text(text):
    translations = {}
    for language in languages:
        translation = GoogleTranslator(source='en', target=language).translate(text)
        translations = translation
    return translations

def main():
    command = listen()
    time.sleep(0.2)
    response = translate_text(command)
    time.sleep(0.2)
    speak(response)

if __name__ == "__main__":
    main()
