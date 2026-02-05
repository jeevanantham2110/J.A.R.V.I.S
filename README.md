# JARVIS AI Assistant

A Python-based voice assistant with GUI interface that can perform various tasks like weather checking, music playing, sending emails, and more.

## Features

- 🎤 Voice recognition and text-to-speech
- 🌤️ Weather information
- 🎵 Music playback
- 📧 Email sending
- 📱 WhatsApp messaging
- ⏰ Alarm/reminder setting
- 🔍 Wikipedia search
- 🌐 Web browsing and Google search
- 🖥️ GUI interface with buttons

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**
   - Copy `.env.example` to `.env`
   - Fill in your API keys and configuration:
     - `OPENWEATHER_API_KEY`: Get from [OpenWeatherMap](https://openweathermap.org/api)
     - `EMAIL` and `EMAIL_PASSWORD`: Your Gmail and app password
     - `DEFAULT_CITY`: Your preferred city for weather
     - `MUSIC_FOLDER`: Path to your music files

3. **Run the Application**
   ```bash
   python Jarvis_1.py
   ```

## Voice Commands

- **Time**: "What time is it?" or "Tell me the time"
- **Weather**: "What's the weather?" or "Weather in [city]"
- **Music**: "Play music"
- **Alarm**: "Set alarm 9 30 meeting" (hour minute message)
- **WhatsApp**: "Send whatsapp +1234567890 14 30 Hello"
- **Email**: "Send email user@example.com Subject Your message here"
- **Wikipedia**: "Wikipedia [search term]" / "Who is [person]" / "About [topic]"
- **Web**: "Open youtube" / "Open google" / "Open github"
- **Search**: "Search [query]"
- **Exit**: "Exit" / "Stop" / "Bye" / "Offline"

## Requirements

- Python 3.7+
- Microphone for voice input
- Internet connection for weather, search, and messaging features
- Windows OS (for music playback using `os.startfile`)

## Troubleshooting

- **Voice not working**: Check if your microphone is working and permissions are granted
- **Music not playing**: Verify the `MUSIC_FOLDER` path contains .mp3, .wav, .m4a, or .flac files
- **Email not sending**: Ensure you're using Gmail app password, not regular password
- **Weather not working**: Check your OpenWeather API key is valid

## Notes

- For Gmail, you need to enable 2-factor authentication and use an app password
- The assistant uses Google's speech recognition service (requires internet)
- WhatsApp messaging uses pywhatkit which opens WhatsApp Web