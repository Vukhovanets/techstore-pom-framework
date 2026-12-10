import random
import string


class DataGenerator:
    FIRST_NAMES = ["Maksym", "Olena", "Andrii", "Iryna", "Taras", "Sofiia"]
    LAST_NAMES = ["Vykhovanets", "Kovalenko", "Bondarenko", "Melnyk", "Shevchenko"]

    @staticmethod
    def random_first_name() -> str:
        return random.choice(DataGenerator.FIRST_NAMES)

    @staticmethod
    def random_last_name() -> str:
        return random.choice(DataGenerator.LAST_NAMES)

    @staticmethod
    def random_postal_code() -> str:
        return "".join(random.choices(string.digits, k=5))

    @staticmethod
    def random_email() -> str:
        suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
        return f"user_{suffix}@techstore.test"

    @staticmethod
    def random_string(length: int = 8) -> str:
        return "".join(random.choices(string.ascii_letters, k=length))