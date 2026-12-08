import secrets
import string

from sqlalchemy.orm import Session

from . import crud

KEY_LENGTH = 4
KEY_ALPHABET = string.digits


def create_random_key(length: int = KEY_LENGTH) -> str:
    return "".join(secrets.choice(KEY_ALPHABET) for _ in range(length))


def create_unique_random_key(db: Session, length: int = KEY_LENGTH) -> str:
    key = create_random_key(length)
    while crud.get_db_url_by_key(db, key):
        key = create_random_key(length)
    return key


def create_secret_key(key: str) -> str:
    if key is None:
        raise ValueError("Secret Key requires non-empty key arg")
    return key + "-" + create_random_key(6)
