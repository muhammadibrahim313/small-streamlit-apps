import speech_recognition as sr
import streamlit as st


@st.cache_resource(show_spinner="Loading the model. The first time takes a moment.")
def load_model():
    from transformers import pipeline  # slow to import, so only when it is needed

    return pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")


def transcribe(audio):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio) as source:
        return recognizer.recognize_google(recognizer.record(source))


st.set_page_config(page_title="Audio Sentiment", page_icon="🎧")
st.title("Audio Sentiment")
st.write("Record or upload a few sentences in English. The app writes down what is said, and tells you if it sounds positive or negative.")

recorded = st.audio_input("Speak a sentence")
uploaded = st.file_uploader("or upload a recording (WAV)", type=["wav"])
audio = recorded or uploaded

if audio:
    st.audio(audio)
    try:
        text = transcribe(audio)
    except sr.UnknownValueError:
        st.error("I could not understand any words. Please try a clearer recording.")
    except sr.RequestError as error:
        st.error(f"The speech service did not answer: {error}")
    except ValueError:
        st.error("This file is not a readable WAV recording.")
    else:
        st.subheader("What was said")
        st.write(text)

        result = load_model()(text, truncation=True)[0]
        st.subheader("How it sounds")
        st.metric("Sentiment", "👍 Positive" if result["label"] == "POSITIVE" else "👎 Negative")
        st.progress(result["score"], text=f"The model is {result['score']:.0%} sure")
        st.caption("It judges only the words, not the tone of the voice.")
st.sidebar.caption("Made by [Muhammad Ibrahim Qasmi](https://ibrahimqasmi.com)")
