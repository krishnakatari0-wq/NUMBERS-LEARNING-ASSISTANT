# Number Learning Assistant

A simple AI-powered learning application built with Streamlit that helps children learn numbers in an interactive way.

Users can enter a number, view its word representation, explore the next sequence of numbers, and listen to the pronunciation using text-to-speech.

## Features

* Convert numbers into words
* Display the next 5–20 numbers in sequence
* Text-to-speech pronunciation using Google Text-to-Speech (gTTS)
* Child-friendly and easy-to-use interface
* Web-based application built with Streamlit

## Demo

Enter a number and click **Learn Numbers** to:

1. View the number in words.
2. See the next numbers in sequence.
3. Listen to the pronunciation of the current and upcoming numbers.

## Technologies Used

* Python
* Streamlit
* num2words
* gTTS (Google Text-to-Speech)

## Project Structure

```text
kids-number-learning-assistant/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd kids-number-learning-assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

## Requirements

```txt
streamlit
num2words
gTTS
```

## How It Works

1. User enters a number.
2. The application converts the number into words using the `num2words` library.
3. It generates a list of the next numbers.
4. A speech message is created.
5. gTTS converts the text into an MP3 audio file.
6. Streamlit plays the audio inside the application.

## Example

Input:

```text
25
```

Output:

```text
25 → Twenty-Five

26 → Twenty-Six
27 → Twenty-Seven
28 → Twenty-Eight
...
```

Audio Output:

```text
"The number 25 is Twenty-Five.
Next number is Twenty-Six.
Next number is Twenty-Seven..."
```

## Future Enhancements

* Voice input support
* Multiple language support
* Animated learning interface
* Number quizzes and games
* Mobile application version
* Offline text-to-speech support


