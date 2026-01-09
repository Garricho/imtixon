import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'tweet_clone.db')}"

SECRET_KEY = "super_secret_key_1234567890"  #
DEBUG = True