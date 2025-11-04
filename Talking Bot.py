"""
Install the Google AI Python SDK

$ pip install google-generativeai

See the getting started guide for more information:
https://ai.google.dev/gemini-api/docs/get-started/python
"""

import os
import pyttsx3
import google.generativeai as genai
import speech_recognition as sr

genai.configure(api_key="Your_API_Key")

recognizer = sr.Recognizer()

generation_config = {
  "temperature": 1,
  "top_p": 0.95,
  "top_k": 64,
  "max_output_tokens": 8192,
  "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
  model_name="gemini-1.5-flash",
  generation_config=generation_config,

)

chat_session = model.start_chat(
  history=[
  ]
)

with sr.Microphone() as source:
  print("Adjusting for ambient noise, please wait...")
  recognizer.adjust_for_ambient_noise(source, duration=1)
  print("Please speak now for up to 5 seconds.")
  try:
  
    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
    print("Recording stopped.")

    text = recognizer.recognize_google(audio)
    print("You said: " + text)
    inst="Instruction: Speak like lord shiva, Reply as god to baktha Question:"
    question = inst + text
    response = chat_session.send_message(question)
    print(response.text)
    engine = pyttsx3.init()
    engine.say(response.text)
    engine.runAndWait()

  except sr.WaitTimeoutError:
    print("Timeout: No speech detected within the time limit.")
  except sr.UnknownValueError:
    print("Google Speech Recognition could not understand audio.")
  except sr.RequestError as e:
    print(f"Could not request results from Google Speech Recognition service; {e}")