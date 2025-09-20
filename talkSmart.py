import wikipedia
import pyttsx3
import pywhatkit
import datetime
import pyjokes
import speech_recognition as sr
import random

voice_assistant = sr.Recognizer()
speech_engine = pyttsx3.init()
available_voices = speech_engine.getProperty('voices')
speech_engine.setProperty('voice', available_voices[1].id)

def speak(text):
    speech_engine.say(text)
    speech_engine.runAndWait()

def listen():
    user_command = ""
    try:
        with sr.Microphone() as mic:
            print("Listening...")
            audio = voice_assistant.listen(mic, timeout=5, phrase_time_limit=8)
            user_command = voice_assistant.recognize_google(audio).lower()
            if "assistant" in user_command:
                user_command = user_command.replace("assistant", "").strip()
                print(f"Recognized command: {user_command}")
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        print("Could not understand audio")
    except sr.RequestError:
        speak("Sorry, I'm having trouble connecting to the service.")
        print("Google Speech API error")
    except Exception as e:
        speak("Something went wrong while listening.")
        print(f"Error: {e}")
    return user_command

def greet_user():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        greet = "Good morning! How can I assist you today?"
    elif 12 <= hour < 18:
        greet = "Good afternoon! What can I do for you?"
    else:
        greet = "Good evening! How can I help?"
    speak(greet)
    print(greet)

def assistant_logic():
    command = listen()
    if not command:
        return

    if "play" in command:
        song_name = command.replace("play", "").strip()
        speak(f"Starting {song_name} on YouTube.")
        pywhatkit.playonyt(song_name)

    elif "time" in command:
        now_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now_time}")
        print(f"Time: {now_time}")

    elif "who is" in command or "tell me about" in command:
        person = command.replace("who is", "").replace("tell me about", "").strip()
        try:
            summary = wikipedia.summary(person, sentences=2)
            speak(summary)
            print(summary)
        except wikipedia.exceptions.DisambiguationError as e:
            speak(f"There are multiple results for {person}, please be more specific.")
            print(f"Options: {e.options}")
        except wikipedia.exceptions.PageError:
            speak(f"Sorry, I could not find information about {person}.")
        except Exception as e:
            speak("An error occurred while fetching information.")
            print(f"Error: {e}")

    elif "joke" in command:
        joke_text = pyjokes.get_joke()
        speak(joke_text)
        print(joke_text)

    elif "hello" in command or "hi" in command:
        greet_user()

    elif "shutdown" in command or "exit" in command:
        speak("Shutting down. Have a great day!")
        print("Assistant shutting down...")
        exit()

    elif "fun fact" in command:
        facts = [
            "Did you know honey never spoils?",
            "A day on Venus is longer than a year on Venus.",
            "Bananas are berries but strawberries are not.",
            "Octopuses have three hearts."
        ]
        fact = random.choice(facts)
        speak(fact)
        print(fact)

    else:
        speak("I didn't catch that, could you repeat?")
        print("Unknown command.")

if __name__ == "__main__":
    greet_user()
    while True:
        assistant_logic()
