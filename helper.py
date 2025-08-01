import random
import string

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string

def create_email(length):
    allowed_chars = string.ascii_lowercase + string.digits + "._%+-"
    first_part = ''.join(random.choice(allowed_chars) for _ in range(length))
    email = f"{first_part}@test.ru"
    return email

def create_data():
    first_name = generate_random_string(5)
    last_name = generate_random_string(8)
    username = generate_random_string(5)
    email = create_email(10)
    password = generate_random_string(12)

    user_data = {
        "first_name": first_name,
        "last_name": last_name,
        "username": username,
        "email": email,
        "password": password
    }

    return user_data
