def send_whatsapp_message(contact, message):
    import pywhatkit as kit
    from datetime import datetime

    # Get the current time
    now = datetime.now()
    hour = now.hour
    minute = now.minute + 2  # Schedule the message to be sent 2 minutes from now

    try:
        kit.sendwhatmsg(contact, message, hour, minute)
        print(f"Message sent to {contact}: {message}")
    except Exception as e:
        print(f"Failed to send message: {e}")