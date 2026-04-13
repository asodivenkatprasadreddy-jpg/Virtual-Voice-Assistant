Budda: Virtual Voice Assistant 🎙️
Budda is a Python-based desktop assistant designed to streamline daily tasks through voice commands. From playing music on YouTube to fetching real-time weather reports, Budda acts as a personalized hands-free interface for your computer.

🚀 Features
Voice Interactivity: Natural language processing using Google Speech Recognition.

Multimedia Control: Search and play music/videos on YouTube instantly.

Real-time Information: * Summarized Wikipedia entries for "Who is..." queries.

Live weather updates for any city.

Latest news headlines via Google News.

Productivity: Instant access to current time, date, and Google searches.
1) Install Required Libraries
You can install all the necessary modules using pip. Run the following command in your terminal:
pip install speechrecognition pyttsx3 pywhatkit wikipedia python-weather GoogleNews
[!NOTE]
Windows Users: If you face issues with PyAudio, you may need to install it via:
pip install pipwin followed by pipwin install pyaudio.
🖥️ UsageRun the script:Bashpython "virtual voice assistant.py"
Wait for the assistant to say: "I am your Budda. Tell me boss.
"Speak your command clearly.
Example CommandsActionWhat to sayYouTube"Play Bohemian Rhapsody
"Wikipedia" Who is Nikola Tesla?
"Weather" Weather in Delhi
"News" Give me the headlines
"Time/Date" What time is it?" or "What is the weekday?
"Exit" Close
⚙️ Technical Details
Speech Engine: pyttsx3 (Offline TTS)

Audio Input: SpeechRecognition (Google Web API)

Asynchronous Logic: The weather module utilizes asyncio for non-blocking data retrieval.

Cooldown System: Built-in time.sleep() prevents the assistant from re-triggering during its own audio output.
