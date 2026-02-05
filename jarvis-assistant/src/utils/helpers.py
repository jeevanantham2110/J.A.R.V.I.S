def load_env_variables():
    """Load environment variables from a .env file."""
    from dotenv import load_dotenv
    import os

    load_dotenv()

    return {
        "EMAIL": os.getenv("EMAIL"),
        "EMAIL_PASSWORD": os.getenv("EMAIL_PASSWORD"),
        "OPENWEATHER_API_KEY": os.getenv("OPENWEATHER_API_KEY"),
        "WHATSAPP_NUMBER": os.getenv("WHATSAPP_NUMBER"),
    }