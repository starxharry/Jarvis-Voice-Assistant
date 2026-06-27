import speech_recognition as sr  # It will capture my voice and convert it into text
import webbrowser # To open links
import pyttsx3 # It will convert text to speech. 
import musicLibrary # Function I made for a list o music videos
import requests # To send requests to interact with an external api 
import json # It formats data returned by web api
from google import genai  # To use gemini 
from dotenv import load_dotenv # To load my api key
import os   # To interact with OS
load_dotenv() # It will load my  api key secretly 
# import gTTs # USE gTTs if I have to use jarvis on big level
recognizer = sr.Recognizer()
# engine = pyttsx3 here so audio drivers remains stable
engine = pyttsx3.init()
def speak(text):
    # engine = pyttsx3.init() I am intializing engine outside so it does not crash drivers by turning them onn and off
    engine.say(text)
    engine.runAndWait()
    # engine.stop # Not including this because if it stops then might not work again. runAndWait hadndles evrything
    
def aiProcess(command):
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=command,
            config={
                "system_instruction": "You are Jarvis. If the user asks you to open ANY website or app, do not say 'I can't do that'. Instead, figure out the URL, and reply with a secret code like this: [OPEN_URL: https://youtube.com]."
            }
        )
        return response.text
    except Exception as e:
        return "Sir, I am having trouble connecting to Google's servers."

def process_command(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        url = "https://newsapi.org/v2/everything"
        secret_news_key = os.getenv("NEWS_API_KEY")
        params = {
            "q": "tesla",
            "sortBy": "publishedAt",
            "apiKey": secret_news_key
        }
        # The rest is upto Ai to tackle
        r = requests.get(url, params=params)
        if r.status_code == 200:
            data = r.json()

            articles = data.get("articles", [])

            if not articles:
                speak("Sorry, I could not find any news")
                return

            speak("Here are the latest headlines")

            for article in articles[:3]:
                speak(article["title"])
    else:
        
        output=aiProcess(c)
        # Python will check if Ai decided to use OPEN
        if "[OPEN_URL:" in output:
            ai_link = output.split("[OPEN_URL: ")[1].split("]")[0].strip()
            
            # Erased the bracket code so Jarvis doesn't say it out loud
            spoken_text = output.replace(f"[OPEN_URL: {ai_link}]", "").strip()
            if spoken_text == "":
                spoken_text = "Opening it for you bro"
                
            speak(spoken_text)
            webbrowser.open(ai_link)
        else:
            speak(output)
        
# 
        
if __name__ == "__main__": 
    while True:   
        speak("Mic testing") 
        # Listen for wake up round -- Jarviss 
        # obtain audio from microphone
        r = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                print(" Speak something : ")
                audio = r.listen(source,timeout = 2,)#phrase_time_limit =1)
                print("Recognizing")
            word = r.recognize_google(audio)
            print(word)
            # For activation of jarvis
            if "jarvis" in word.lower():
                speak("Yeah what's up")
                while True:
                    try:
                        with sr.Microphone() as source:
                            print(" Jarvis activated : ")
                            audio = r.listen(source, timeout= 5, phrase_time_limit=10)
                            print("Processing")
                            command = r.recognize_google(audio)
                            print(f"You said {command}")
                            if "go to sleep" in command or "stop listening" in command:
                                print("Going to sleep")
                                break
                            print("Rooting command")
                            process_command(command)
                            print("Command finsihed routing")
                    except sr.WaitTimeoutError:     
                        print("Time out ! Waiting for command ")
                    except sr.UnknownValueError:
                        print("Command is not clear speak again")
                    except Exception as e:
                        print(f"Error inside loop. Error is : {e}")
                    
            
            
            
        except sr.UnknownValueError:
            print("Bhai kuch samaj nahi aye")
        except sr.RequestError as e:
            print("Jarvis error ; {}".format(e))
    
    