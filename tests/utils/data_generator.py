import random
import string
from faker import Faker

class DataGenerator:
    """
    Генератор тестовых данных с возможностью кастомизации параметров.
    """

    def __init__(self, domain="gmail.com", prefix="testUser"):
        self.domain = domain
        self.prefix = prefix
        self.faker = Faker()

    def generate_random_email(self, domain=None, prefix=None, length=8):

        domain = domain if domain else self.domain
        prefix = prefix if prefix else self.prefix
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
        return f"{prefix}{random_string}@{domain}"

    def generate_random_name(self):

        return f"{self.faker.first_name()} {self.faker.last_name()}"

    def generate_random_password(self, min_length=8, max_length=20, special_chars="?@#$%^&*|:", require_special=False):
        """
        Генерация пароля с кастомизацией.
        :param min_length: Минимальная длина пароля
        :param max_length: Максимальная длина пароля
        :param special_chars: Допустимые спецсимволы
        :param require_special: Требовать хотя бы один спецсимвол
        """
        letters = random.choice(string.ascii_letters)
        digits = random.choice(string.digits)
        specials = random.choice(special_chars) if require_special else ""
        all_chars = string.ascii_letters + string.digits + special_chars
        base_length = 2 + (1 if require_special else 0)
        remaining_length = random.randint(min_length, max_length) - base_length
        remaining_chars = ''.join(random.choices(all_chars, k=remaining_length))

        password = list(letters + digits + specials + remaining_chars)
        random.shuffle(password)
        return ''.join(password)

