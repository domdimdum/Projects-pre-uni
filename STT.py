import speech_recognition as sr
import whisper
import os

whisper_model_path = os.path.expanduser("~/.cache/whisper/base.pt")
whisper_model = whisper.load_model("base")
recognizer = sr.Recognizer()
microphone = sr.Microphone()

def recognize_speech():
    with microphone as source:
        print("Please speak something...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        with open("temp_audio.wav", "wb") as f:
            f.write(audio.get_wav_data())
        result = whisper_model.transcribe("temp_audio.wav")
        if result and result['text']:
            print("You said:", result['text'])
            return result['text'].lower()
        return None
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return None
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return None

recognize_speech()