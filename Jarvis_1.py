import os
import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import tkinter as tk
import pywhatkit
import smtplib
import threading
import requests
import random
import socket
from email.message import EmailMessage
from dotenv import load_dotenv
from textblob import TextBlob  # Sentiment analysis

# Load environment variables
load_dotenv()

CONFIG = {
    "GOOGLE_API_KEY": os.getenv("GOOGLE_API_KEY"),
    "OPENWEATHER_API_KEY": os.getenv("OPENWEATHER_API_KEY"),
    "DEFAULT_CITY": os.getenv("DEFAULT_CITY", "Erode"),
    "MUSIC_FOLDER": os.getenv("MUSIC_FOLDER", "C:/Users/Public/Music"),
    "EMAIL": os.getenv("EMAIL"),
    "EMAIL_PASSWORD": os.getenv("EMAIL_PASSWORD")
}


class JarvisAssistant:
    def __init__(self, output_text=None):
        self.output_text = output_text
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True

    # --- FIXED SPEAK FUNCTION ---
    def speak(self, text):
        print(f"JARVIS: {text}")        # Console
        if self.output_text:
            self.output_text.set(text)  # GUI updates immediately

        def run_tts():
            try:
                engine = pyttsx3.init()
                engine.say(text)
                engine.runAndWait()
                engine.stop()
            except Exception as e:
                print(f"Speech error: {e}")

        threading.Thread(target=run_tts, daemon=True).start()

    # --- helper: run any function in background ---
    def run_in_background(self, func, *args, **kwargs):
        threading.Thread(target=func, args=args, kwargs=kwargs, daemon=True).start()

    # --- LISTEN FUNCTION ---
    def listen(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            self.speak("Listening...")
            try:
                audio = recognizer.listen(source, timeout=5)
                query = recognizer.recognize_google(audio).lower()
                print(f"You said: {query}")
                return query
            except sr.WaitTimeoutError:
                self.speak("No speech detected.")
                return ""
            except sr.UnknownValueError:
                self.speak("Sorry, I could not understand.")
                return ""
            except Exception as e:
                self.speak(f"Error: {e}")
                return ""

    def check_internet(self):
        try:
            socket.create_connection(("www.google.com", 80), timeout=2)
            return True
        except OSError:
            return False

    def greet_user(self):
        self.speak("I am Jarvis. How can I help you today?")

    # --- BASIC FUNCTIONS ---
    def get_time(self):
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        self.speak(f"The time is {time_str}")

    def get_weather(self, city=None):
        city = city or CONFIG["DEFAULT_CITY"]
        api_key = CONFIG["OPENWEATHER_API_KEY"]
        if not api_key:
            self.speak("API key not configured.")
            return
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url).json()
            if response.get("cod") != 200:
                self.speak(f"Could not find weather for {city}")
                return
            temp = response["main"]["temp"]
            condition = response["weather"][0]["description"]
            humidity = response["main"]["humidity"]
            wind = response["wind"]["speed"]
            msg = f"The weather in {city} is {condition}. Temperature: {temp}°C, Humidity: {humidity}%, Wind Speed: {wind} m/s."
            self.speak(msg)
        except Exception as e:
            self.speak(f"Error getting weather: {e}")

    def play_music(self):
        try:
            if not os.path.exists(CONFIG["MUSIC_FOLDER"]):
                self.speak(f"Music folder not found: {CONFIG['MUSIC_FOLDER']}")
                return
            songs = [f for f in os.listdir(CONFIG["MUSIC_FOLDER"]) if f.endswith(('.mp3', '.wav', '.m4a', '.flac'))]
            if not songs:
                self.speak("No music found in the music folder.")
                return
            selected = random.choice(songs)
            os.startfile(os.path.join(CONFIG["MUSIC_FOLDER"], selected))
            self.speak(f"Playing {os.path.splitext(selected)[0]}")
        except Exception as e:
            self.speak(f"Couldn't play music: {e}")

    def set_alarm(self, hour, minute, msg):
        def alarm_thread():
            while True:
                now = datetime.datetime.now()
                if now.hour == hour and now.minute == minute:
                    self.speak(f"Reminder: {msg}")
                    break
                threading.Event().wait(30)
        threading.Thread(target=alarm_thread, daemon=True).start()
        self.speak(f"Alarm set for {hour:02d}:{minute:02d} - {msg}")

    def send_whatsapp(self, number, message, hour, minute):
        try:
            pywhatkit.sendwhatmsg(number, message, hour, minute)
            self.speak(f"Message scheduled for {hour:02d}:{minute:02d}")
        except Exception as e:
            self.speak(f"Failed: {str(e)}")

    def send_email(self, to_email, subject, content):
        if not CONFIG["EMAIL"] or not CONFIG["EMAIL_PASSWORD"]:
            self.speak("Email not configured.")
            return
        try:
            email = EmailMessage()
            email["From"] = CONFIG["EMAIL"]
            email["To"] = to_email
            email["Subject"] = subject
            email.set_content(content)
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                smtp.login(CONFIG["EMAIL"], CONFIG["EMAIL_PASSWORD"])
                smtp.send_message(email)
            self.speak("Email sent successfully.")
        except Exception as e:
            self.speak(f"Email error: {str(e)}")

    def search_wikipedia(self, query):
        try:
            import wikipedia
            wikipedia.set_lang("en")
            summary = wikipedia.summary(query, sentences=2)
            self.speak(f"According to Wikipedia: {summary}")
        except wikipedia.exceptions.DisambiguationError as e:
            self.speak("Your query has multiple meanings. Showing the most relevant one.")
            summary = wikipedia.summary(e.options[0], sentences=2)
            self.speak(summary)
        except wikipedia.exceptions.PageError:
            self.speak("Sorry, I couldn't find any information on Wikipedia for that query.")
        except Exception as e:
            self.speak(f"An error occurred while searching Wikipedia: {str(e)}")

    def open_website(self, site):
        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://www.github.com",
            "stackoverflow": "https://stackoverflow.com"
            }
        if site in sites:
            webbrowser.open(sites[site])
            self.speak(f"Opening {site}")
        else:
            self.speak(f"Unknown site: {site}")

    def google_search(self, query):
        try:
            pywhatkit.search(query)
            self.speak(f"Searching for {query} on Google")
        except Exception as e:
            self.speak(f"Search error: {str(e)}")

    def analyze_sentiment(self, user_input):
        analysis = TextBlob(user_input)
        polarity = analysis.sentiment.polarity

        if "anxious" in user_input or "nervous" in user_input:
            self.speak("I sense some anxiety. Take a deep breath with me: inhale... hold... and exhale slowly.")
            self.speak("Try this: breathe in for 4 seconds, hold for 4 seconds, exhale for 6 seconds. Repeat a few times.")
            return "anxious"

        elif polarity < -0.3:  # Sad
            self.speak("I’m sorry you’re feeling low. Remember, tough times don’t last but strong people do. You are stronger than you think.")
            return "sad"

        elif polarity > 0.3:  # Happy
            self.speak("That’s wonderful to hear! Keep spreading positivity, your good vibes are contagious!")
            return "happy"

        else:
            return "neutral"

    def process_command(self, command):
        command = command.lower()
        if not command:
            return False
        if any(word in command for word in ["exit", "stop", "bye", "offline"]):
            self.speak("Shutting down. Goodbye!")
            return True
        elif "time" in command:
            self.run_in_background(self.get_time)
        elif "weather" in command:
            self.run_in_background(self.get_weather)
        elif "play music" in command:
            self.run_in_background(self.play_music)
        elif "set alarm" in command:
            try:
                parts = command.split()
                alarm_index = parts.index("alarm")
                hour = int(parts[alarm_index + 1])
                minute = int(parts[alarm_index + 2])
                msg = " ".join(parts[alarm_index + 3:]) or "Alarm"
                if 0 <= hour <= 23 and 0 <= minute <= 59:
                    self.run_in_background(self.set_alarm, hour, minute, msg)
                else:
                    self.speak("Please provide valid time. Hour: 0-23, Minute: 0-59")
            except:
                self.speak("Please say: set alarm 9 30 meeting")
        elif "send whatsapp" in command:
            try:
                parts = command.split()
                number = parts[2]
                hour = int(parts[3])
                minute = int(parts[4])
                msg = " ".join(parts[5:]) or "Hello"
                self.run_in_background(self.send_whatsapp, number, msg, hour, minute)
            except:
                self.speak("Say: send whatsapp +1234567890 14 30 Hello")
        elif "send email" in command:
            try:
                parts = command.split()
                to_email = parts[2]
                subject = parts[3]
                content = " ".join(parts[4:]) or "No content"
                if "@" not in to_email or "." not in to_email:
                    self.speak("Please provide a valid email address")
                else:
                    self.run_in_background(self.send_email, to_email, subject, content)
            except:
                self.speak("Say: send email email@example.com Subject Message")
        elif "wikipedia" in command or "who is" in command or "what is" in command or "tell me about" in command:
            search_query = command.replace("search", "").replace("on wikipedia", "").replace("in wikipedia", "").replace("who is", "").replace("what is", "").replace("tell me about", "").strip()
            if search_query:
                self.run_in_background(self.search_wikipedia, search_query)
            else:
                self.speak("What would you like me to search on Wikipedia?")
        elif any(site in command for site in ["open youtube", "open google", "open github", "open stackoverflow"]):
            site = command.split()[1]
            self.run_in_background(self.open_website, site)
        elif "search" in command and "who is" not in command and "about" not in command:
            query = command.replace("search", "").strip()
            if query:
                self.run_in_background(self.google_search, query)
            else:
                self.speak("What would you like me to search?")
        elif "who are you" in command or "your name" in command:
            self.speak("I am JARVIS, your personal assistant.")
        else:
            sentiment = self.analyze_sentiment(command)
            if sentiment == "neutral":
                self.speak("I'm not sure how to help with that. Try something else.")
        return False

    def start(self):
        if not self.check_internet():
            self.speak("Warning: No internet connection. Some features may not work.")
        self.greet_user()


class JarvisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("JARVIS AI Assistant")
        self.root.geometry("800x500")
        self.root.configure(bg="#1e1e2e")

        self.output_text = tk.StringVar()
        self.output_text.set("JARVIS is initializing...")

        self.assistant = JarvisAssistant(self.output_text)
        self.setup_gui()
        self.assistant.start()

    def setup_gui(self):
        header = tk.Label(
            self.root, text="JARVIS AI Assistant",
            font=("Arial", 20, "bold"),
            bg="#313244", fg="#cdd6f4"
        )
        header.pack(fill=tk.X, pady=10)

        output_frame = tk.Label(
            self.root, textvariable=self.output_text,
            wraplength=700, justify=tk.LEFT,
            bg="#1e1e2e", fg="#cdd6f4",
            font=("Arial", 12)
        )
        output_frame.pack(padx=10, pady=20, fill=tk.BOTH, expand=True)

        input_frame = tk.Frame(self.root, bg="#1e1e2e")
        input_frame.pack(fill=tk.X, pady=5)

        tk.Label(
            input_frame, text="Enter Command:",
            font=("Arial", 12),
            bg="#1e1e2e", fg="#89b4fa"
        ).pack(side=tk.LEFT, padx=5)

        self.command_entry = tk.Entry(input_frame, font=("Arial", 12), width=50)
        self.command_entry.pack(side=tk.LEFT, padx=5, expand=True)
        self.command_entry.bind("<Return>", lambda e: self.process_text_command())

        button_frame = tk.Frame(self.root, bg="#1e1e2e")
        button_frame.pack(pady=10)

        buttons = [
            ("🎤 Voice Command", self.process_voice_command),
            ("🌤️ Check Weather", lambda: self.assistant.run_in_background(self.assistant.get_weather)),
            ("🎵 Play Music", lambda: webbrowser.open("https://open.spotify.com")),
            ("📧 Test Email", self.send_test_email),
            ("❌ Exit", self.root.quit)
        ]

        for text, command in buttons:
            tk.Button(
                button_frame, text=text,
                font=("Arial", 10),
                bg="#89b4fa", fg="#1e1e2e",
                padx=10, pady=5,
                command=command
            ).pack(side=tk.LEFT, padx=5)

    def process_voice_command(self):
        threading.Thread(target=self._process_voice, daemon=True).start()

    def _process_voice(self):
        command = self.assistant.listen()
        if command:
            self.assistant.run_in_background(self.assistant.process_command, command)

    def process_text_command(self):
        command = self.command_entry.get().strip()
        if command:
            self.command_entry.delete(0, tk.END)
            self.assistant.run_in_background(self.assistant.process_command, command)

    def send_test_email(self):
        if CONFIG["EMAIL"] and CONFIG["EMAIL_PASSWORD"]:
            self.assistant.run_in_background(
                self.assistant.send_email,
                CONFIG["EMAIL"], "Test from JARVIS",
                "This is a test email from your JARVIS assistant."
            )
        else:
            self.output_text.set("Email credentials not configured.")


if __name__ == "__main__":
    root = tk.Tk()
    app = JarvisGUI(root)
    root.mainloop()
