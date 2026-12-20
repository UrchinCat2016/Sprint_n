from secrets import token_hex
from uuid import uuid4

from data import TEST_EMAIL_DOMAIN


def generate_email():
    return f"qa-{uuid4().hex}@{TEST_EMAIL_DOMAIN}"


def generate_credentials():
    return {"email": generate_email(), "password": f"Qa!{token_hex(16)}"}
