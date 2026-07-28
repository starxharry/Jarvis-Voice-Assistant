# Jarvis Voice Assistance :

"A custom voice-activated desktop assistant built in Python that listens to microphone commands, handles local actions like music
and news, and routes complex prompts through the Gemini API. "

# Core features :
. Wake Word Activation : Uses the speech recognition library to constantly listen for the word "Jarvis" before waking up
  and entering an active command loop.

. AI Routing and Action System : Built a custom router using Gemini 2.5 Flash with system instructions.
  If the user asks to open a website, the AI dynamically injects a secret token (`[OPEN_URL]`) so Jarvis parses the link, speaks
  a clean response and opens the browser automatically.

. News Integration : Connects to the NewsAPI to fetch the latest headlines and read them out loud to the user.

. Driver Stability : Initialized the text-to-speech engine globally outside functions to prevent audio driver crashes and looping issues.

# What I learned :
Building this assistant taught me how to handle real time microphone streams, manage continuous loops with timeout error handling
and combine local command logic with Ai Api.

# Tech Stack :
* Language : Python (3.10)
* Libraries : speech_recognition, pyttsx3, requests, google-genai, python-dotenv, os and json

# How to Run It Locally

1. Clone the repo:
   ```bash
   git clone [https://github.com/yourusername/jarvis-assistant.git](https://github.com/yourusername/jarvis-assistant.git)
   cd jarvis-assistant
