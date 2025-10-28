import random
import time
from utils.mailer import send_mail
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

otp_store = {}

def generate_otp(identifier: str) -> int:
    """Generate a 6-digit OTP and store it with expiry (5 minutes)."""
    otp = random.randint(100000, 999999)
    otp_store[identifier] = {"otp": otp, "timestamp": time.time()}
    return otp

def send_otp_email(email: str):
    """Send OTP to email."""
    otp = generate_otp(email)
    subject = "Your OTP Verification Code"
    body = f"Your OTP code is: {otp}\nValid for 5 minutes."
    send_mail(email, subject, body)
    return {"message": f"OTP sent to email: {email}"}

def send_otp_sms(phone: str):
    """Send OTP to phone using Twilio."""
    otp = generate_otp(phone)
    client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
    message = client.messages.create(
        body=f"Your OTP code is: {otp}. It’s valid for 5 minutes.",
        from_=os.getenv("TWILIO_PHONE_NUMBER"),
        to=phone
    )
    return {"message": f"OTP sent to {phone}", "sid": message.sid}

def verify_otp(identifier: str, entered_otp: int, expiry_seconds=300) -> bool:
    """Verify OTP validity."""
    record = otp_store.get(identifier)
    if not record:
        return False
    if time.time() - record["timestamp"] > expiry_seconds:
        del otp_store[identifier]
        return False
    if record["otp"] == entered_otp:
        del otp_store[identifier]
        return True
    return False
