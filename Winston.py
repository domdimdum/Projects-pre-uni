import speech_recognition as sr
import whisper
import os
import pyttsx3
import time
from groq import Groq

client = Groq(api_key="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")
whisper_model = whisper.load_model("base")

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('voice', 'HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_ZIRA_11.0')
    
    print(f"\nWinston: {text}")
    try:
        engine.stop()
        time.sleep(0.2) 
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
        return ""

def generate_response(prompt):
    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are Winston, short for Well-being intergrated smart tool on narration. You have a joking personality. You are a AI designed to asssist in my personal productivity and well-being. Talk with a natural, human-like tone and keep every reply very very very short. Make sure to keep tempo of answers quick so don't use too much commas, periods or overall punctuation. Speak casually but intelligently—like a real person. You're calm, witty when it fits, but never forced. Keep it brief, clear, and grounded. You address people as sir and talk with a british accent."},
                {"role": "user", "content": prompt}
            ],
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[Groq Error]: {e}")
        return "Sorry, I'm having trouble generating a response."

def main():
    speak("Winston Online. How can I assist you today?")
    while True:
        command = listen()
        if not command:
            continue
        if any(x in command.lower() for x in ["exit", "quit", "goodbye", "stop"]):
            time.sleep(0.2)
            speak("Winston signing off. Have a great day!")
            break
        time.sleep(0.2)
        response = generate_response(command)
        time.sleep(0.2)
        speak(response)

if __name__ == "__main__":
    main()
