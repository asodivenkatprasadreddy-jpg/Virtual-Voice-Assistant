
# Add 'time' to your imports
import speech_recognition as sr
import pyttsx3
import datetime as dt
import pywhatkit as pk
import wikipedia as wiki
import asyncio
import python_weather as pw
from GoogleNews import GoogleNews
import time  # <-- NEW IMPORT

GoogleNews = GoogleNews()

listener = sr.Recognizer()  # speech recognization is a listener
speaker = pyttsx3.init()

# RATE
rate = speaker.getProperty('rate')  # getting details of current speaking rate
speaker.setProperty('rate', 150)  # setting up new voice rate


def speak(text):
    # Changed 'yes boss' to a period for smoother flow, but kept your original structure
    speaker.say('Yes boss. ' + text)
    speaker.runAndWait()


def speak_ex(text):
    speaker.say(text)
    speaker.runAndWait()


va_name = 'Budda'
speak_ex("I am your " + va_name + " Tell me boss")


def take_command():
    command = ''
    try:
        with sr.Microphone() as source:  # listner recognize speech from microphone
            print("Say something!...")
            voice = listener.listen(source)  # voice means audio data here
            command = listener.recognize_google(voice)  # command audio to text format
            command = command.lower()
            if va_name in command:
                command = command.replace(va_name + " ", " ")
                # Removed 'speak(command)' here, it will be handled in the main loop
    except sr.UnknownValueError:
        # Catch case where it hears something but can't understand
        return "Unknown command or silence"
    except sr.RequestError:
        # Catch case where there's a problem with the Google API connection
        return "Connection error"
    except:
        print("Please check your microphone...")
        return "Microphone error"
    return command


# --- MAIN EXECUTION LOOP ---
while True:
    user_command = take_command()
    print(f"User Command: {user_command}")

    # Remove the redundant 'speak(user_command)' here!
    # Your action blocks handle the speaking now.

    if user_command in ["Unknown command or silence", "Connection error", "Microphone error"]:
        # Skip action and cooldown if no valid command was heard
        time.sleep(3)
        if user_command == "Unknown command or silence":
            # You can decide if you want to respond to silence/misunderstanding
            # speak_ex("I didn't quite catch that. Could you repeat?")
            pass
        continue  # Go straight back to listening

    # --- START ACTION BLOCKS ---
    if 'close' in user_command:
        try:
         speak("See you again boss...")
         break
        except:
         print("See you again boss...")
    elif 'time' in user_command:
        cur_time = dt.datetime.now().strftime("%I:%M %p")
        print(cur_time)
        speak_ex(cur_time)
        time.sleep(3)  # <-- COOLDOWN
    elif 'weekday' in user_command:
        week_day = dt.datetime.now().strftime("%A")
        print("Today is ", week_day)
        speak_ex("Today is " + week_day)
        time.sleep(3)  # <-- COOLDOWN
    elif 'play' in user_command:
        user_command = user_command.replace('play', '').strip()  # Added .strip()
        print('Playing ', user_command)
        speak('playing ' + user_command + ' enjoy boss')
        pk.playonyt(user_command)
        time.sleep(3)  # Longer pause, as a browser tab is now open
    elif 'search for ' in user_command or 'google' in user_command:
        search_term = user_command.replace('search for ', '').replace('google', '').strip()
        print('Searching for ', search_term)
        speak('Searching for ' + search_term)
        pk.search(search_term)
        time.sleep(5)  # <-- COOLDOWN
    elif 'who is ' in user_command:
        search_term = user_command.replace('who is ', '').strip()
        speak(f"Looking up {search_term}")
        try:
            info = wiki.summary(search_term, sentences=2)  # Limit sentences for a quicker response
            print(info)
            speak_ex(info)
            time.sleep(3)  # <-- COOLDOWN
        except Exception as e:
            speak_ex("Sorry boss, I couldn't find that information.")
            time.sleep(2)
    elif 'headline' in user_command:
        # This function is complex and might take time; I recommend simplifying it for a VA
        speak('Fetching today\'s news headlines')
        GoogleNews.get_news('Today news')
        GoogleNews.result()
        headlines = GoogleNews.gettext()
        if headlines:
            top_headlines = ' '.join(headlines[1:5])
            print(top_headlines)
            speak_ex(top_headlines)
            time.sleep(5)  # <-- COOLDOWN
        else:
            speak_ex("I couldn't retrieve the news right now.")
            time.sleep(2)
    elif "how are you" in user_command:
        speak_ex("I am fine boss, what about you?")
        time.sleep(2)  # <-- COOLDOWN
    elif 'weather' in user_command:
        # ... (keep your weather logic, just add time.sleep at the end)
        city = "delhi"

        if 'in' in user_command:
            try:
                city_part = user_command.split('weather in')[-1].strip()
                if city_part:
                    city = city_part
            except:
                pass


        async def get_weather(location):
            async with pw.Client(format=pw.METRIC) as client:
                weather = await client.get(location)
                return f"The current temperature in {location} is {weather.current.temperature}°C, and the sky is {weather.current.description}."


        speak(f"Fetching weather for {city}")
        print(f"Fetching weather for {city}...")

        try:
            weather_report = asyncio.run(get_weather(city))
            print(weather_report)
            speak_ex(weather_report)
            time.sleep(3)  # <-- COOLDOWN after success
        except Exception:
            error_msg = f"Sorry boss, I couldn't get the weather for {city}. Please check the city name."
            print(error_msg)
            speak_ex(error_msg)
            time.sleep(2)  # <-- COOLDOWN after failure
    else:
        speak_ex('Please say it again boss')
        time.sleep(2)