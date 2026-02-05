# JARVIS: A Voice-Controlled Intelligent Assistant

## Overview
JARVIS (Just A Rather Very Intelligent System) is an advanced Python-based desktop assistant designed for multimodal human-computer interaction through voice commands and a graphical user interface (GUI). It integrates speech recognition, text-to-speech synthesis, sentiment analysis, and multi-threading to perform various tasks such as retrieving weather updates, playing music, sending emails, scheduling reminders, and conducting web searches.

## Motivation
The motivation behind JARVIS is to create a lightweight, open-source, and customizable assistant that runs locally, offering similar functionality to existing digital assistants while ensuring user privacy and flexibility.

## Features
- **Voice Recognition**: Understands user commands via Google's Speech-to-Text.
- **Speech Synthesis**: Communicates responses using Pyttsx3.
- **Weather Updates**: Fetches real-time weather data via OpenWeather API.
- **Email Automation**: Sends secure emails using SMTP with credentials hidden in environment variables.
- **WhatsApp Messaging**: Automates message scheduling using PyWhatKit.
- **Music Playback**: Plays songs from local folders at random.
- **Reminders/Alarms**: Sets time-based notifications with speech output.
- **Sentiment Analysis**: Detects emotional tone via TextBlob and responds empathetically.
- **Wikipedia & Google Search**: Retrieves and summarizes online information.
- **Multi-threaded Execution**: Handles concurrent tasks without lag.

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/jarvis-assistant.git
   ```
2. Navigate to the project directory:
   ```
   cd jarvis-assistant
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the application, execute the following command:
```
python src/main.py
```

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments
- Special thanks to the developers of the libraries and APIs used in this project.