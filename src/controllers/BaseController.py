
from helpers.config import get_app_settings, Settings
import os
import random
import string


class BaseController:
    def __init__(self):
        self.app_settings = get_app_settings()

        # Move one directory up: controllers -> src
        self.base_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__)))

        self.file_dir = os.path.join(self.base_dir, "assets", "files")
        os.makedirs(self.file_dir, exist_ok=True)

    def get_base_info(self):
        return {
            "message": "Welcome to the Base Controller!"
        }

    def generate_random_string(self, length: int = 8) -> str:
        return ''.join(random.choices(
            string.ascii_letters + string.digits, k=length
        ))
