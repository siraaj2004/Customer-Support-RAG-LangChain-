import os
import secrets


def generate_token():
    return secrets.token_urlsafe(32)


def authenticate_user(username, password):
    admin_user = os.getenv("ADMIN_USER", "")
    admin_password = os.getenv("ADMIN_PASSWORD", "")
    if admin_user and admin_password and secrets.compare_digest(username, admin_user) \
            and secrets.compare_digest(password, admin_password):
        return generate_token()
    return None
