from google import genai
from dotenv import load_dotenv
import os
import streamlit as st
from gtts import gTTS
import io


#loading the env variables
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key=my_api_key)


#note generator
def note_generator(images):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, "Summarize the picture in note format at max 100 words, make sure to add necessary markdown to differentiate different sections"],

    )

    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang = 'en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(image,difficulty):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, f"Generate 3 quizes based on {difficulty} "],

    )
    return response.text