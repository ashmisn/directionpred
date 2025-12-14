# notifier.py -- Twilio WhatsApp notifier
import os
from twilio.rest import Client

TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_TOKEN = os.getenv('TWILIO_TOKEN')
TWILIO_WHATSAPP_FROM = os.getenv('TWILIO_WHATSAPP_FROM')  # e.g. 'whatsapp:+1415XXXX'

client = None
if TWILIO_SID and TWILIO_TOKEN:
    client = Client(TWILIO_SID, TWILIO_TOKEN)


def send_whatsapp(to_number: str, message: str) -> dict:
    if client is None:
        return {'ok': False, 'error': 'twilio not configured'}
    message = client.messages.create(
        from_=TWILIO_WHATSAPP_FROM,
        body=message,
        to=f'whatsapp:{to_number}'
    )
    return {'ok': True, 'sid': message.sid}