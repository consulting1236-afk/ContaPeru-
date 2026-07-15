import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_DIR = os.path.join(BASE_DIR, "database")
DATABASE_NAME = "contaperu.db"
DATABASE_PATH = os.path.join(DATABASE_DIR, DATABASE_NAME)

os.makedirs(DATABASE_DIR, exist_ok=True)