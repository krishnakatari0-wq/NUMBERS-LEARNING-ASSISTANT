import streamlit as st
import pyttsx3
from num2words import num2words

# Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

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
    max_value=10,
    value=5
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

    speak(speech_text)