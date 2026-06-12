# accounts/utils.py

import random
import string


def generate_otp():
    """
    Generate 4 digit OTP
    """

    otp = random.randint(1000, 9999)

    return otp


def generate_verification_token(length=20):
    """
    Generate random verification token
    """

    characters = string.ascii_letters + string.digits

    token = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return token


def generate_username(name):
    """
    Generate username from name
    """

    random_number = random.randint(100,999)

    username = f"{name}{random_number}"

    return username