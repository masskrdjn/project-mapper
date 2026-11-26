from secrets import token_urlsafe

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from models import Session


def verify_password(password, password_hash):
    try:
        return PasswordHasher().verify(password_hash, password)
    except VerifyMismatchError:
        return False


def create_session(user_id):
    token = token_urlsafe(32)
    Session.create(token, user_id)
    return token


def delete_session(token):
    Session.delete(token)
