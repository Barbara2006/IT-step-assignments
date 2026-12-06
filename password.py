from collections import Counter


class User:
    def __init__(self, name, lastname, age, username, password):
        self.name = name
        self.lastname = lastname
        self.age = age
        self.username = username
        self.password = password


SPECIAL_CHARACTERS = "!@#$%^&*()"


def password_validator(user):
    password = user.password

    if not isinstance(password, str):
        return False

    if len(password) < 8:
        return False

    if not any(char.isupper() for char in password):
        return False

    if not any(char.islower() for char in password):
        return False

    if not any(char.isdigit() for char in password):
        return False

    if not any(char in SPECIAL_CHARACTERS for char in password):
        return False

    if any(count > 2 for count in Counter(password).values()):
        return False

    lowered = password.lower()
    personal_data = [user.name, user.lastname, user.age]
    for item in personal_data:
        text = str(item).strip().lower()
        if text and text in lowered:
            return False

    return True
