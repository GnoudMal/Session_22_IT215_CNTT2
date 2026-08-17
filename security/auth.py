from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv 
import jwt
import os


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")


def generate_access_token(username: str):
    now = datetime.now(timezone.utc)

    expire_time = now + timedelta(minutes=30)

    payload = {"sub": username, "iat": now.timestamp(), "exp": expire_time}

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str):
    return jwt.decode(token, SECRET_KEY, [ALGORITHM])

# Example usage:
print(generate_access_token("Duongvt"))
