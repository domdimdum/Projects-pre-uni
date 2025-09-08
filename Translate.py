from deep_translator import GoogleTranslator

languages = ['zh-TW']  # Traditional Chinese
text = input("Enter text to translate: ")

for language in languages:
    translation = GoogleTranslator(source='en', target=language).translate(text)
    print(f"{language}: {translation}")
