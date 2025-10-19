#pip install pocketsphinx

import speech_recognition as sr
import webbrowser
import pyttsx3   # text to speech
import musicLibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# GNews Api Free usage
newsapi = "3f10b7c066887f5edadff1204ef96b49"
category = "general"
url = f"https://gnews.io/api/v4/top-headlines?category=' + {category} + '&lang=en&country=us&max=10&apikey=' + {newsapi}"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r = requests.get(url)
        if recognizer.status_code == 200:
            # Parse the json response
            data = r.json()

            # Extract app article
            articles = data.get('articles',[])

            # print the hadlines
            for arc in articles:
                speak(arc['title'])
    else:
        # Let OpenAi handel the request
        pass


if __name__ == "__main__":
    speak(".........Initializing jarvis.........")
    # Listin for the wake word jarves

    while True:
        # Listen for the wake up word "jarvis"
        # obtain audio from the microphone
        # r = sr.Recognizer()
        
        print("recognizing.......")
        # recognize speech using sphinx
        try:
            with sr.Microphone() as source:
                print("Listening......")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)
            speak(word)
            if word.lower() == "jarvis":
                speak("Yes sir What can i help you today?")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Activated.......")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    
                    processCommand(command)


        except sr.UnknownValueError:
            print("Sorry, I could not understand.")
        except sr.RequestError as e:
            print("API unavailable; {0}".format(e))
        except Exception as e:
            print("Unexpected error: {0}".format(e))

