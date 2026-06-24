import streamlit as st
from num2words import num2words
from gtts import gTTS
import tempfile

st.set_page_config(
    page_title="Kids Number Learning Assistant",
    page_icon="🔢"
)

st.title("🔢 Kids Number Learning Assistant")

number = st.number_input(
    "Enter a number",
    min_value=0,
    max_value=1000000,
    step=1
)

count = st.slider(
    "How many next numbers?",
    min_value=5,
    max_value=20,
    value=15
)

if st.button("Learn Numbers"):

    current_text = num2words(number).title()

    st.subheader("Current Number")
    st.write(f"{number} → {current_text}")

    speech_text = f"The number {number} is {current_text}. "

    next_numbers = []

    for i in range(1, count + 1):
        next_num = number + i
        next_text = num2words(next_num).title()

        next_numbers.append(
            f"{next_num} → {next_text}"
        )

        speech_text += f"Next number is {next_text}. "

    st.subheader("Next Numbers")

    for item in next_numbers:
        st.write(item)

    # Convert text to speech
    tts = gTTS(text=speech_text, lang="en")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        tts.save(fp.name)
        audio_file = fp.name

    st.audio(audio_file, format="audio/mp3", autoplay=True)