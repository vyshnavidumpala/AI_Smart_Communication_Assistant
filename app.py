from flask import Flask, render_template, request, jsonify
import pyttsx3
import speech_recognition as sr
from googletrans import Translator

app = Flask(__name__)

# 🔊 TTS engine
engine = pyttsx3.init()

# 🌍 Translator
translator = Translator()


# 🏠 Home
@app.route('/')
def home():
    return render_template('index.html')


# 🔊 TEXT TO SPEECH
@app.route('/speak', methods=['POST'])
def speak_text():
    data = request.json['text']
    engine.say(data)
    engine.runAndWait()
    return jsonify({"status": "done"})


# 🎤 SPEECH TO TEXT
@app.route('/speech-to-text')
def speech_to_text():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
    except:
        text = "Sorry, not understood"

    return jsonify({"text": text})


# 🌍 TRANSLATION
@app.route('/translate', methods=['POST'])
def translate_text():
    data = request.json
    text = data['text']
    lang = data['lang']

    translated = translator.translate(text, dest=lang)

    return jsonify({
        "translated_text": translated.text
    })


if __name__ == '__main__':
    app.run(debug=True)