import os
from dotenv import load_dotenv

# Загружаем переменные из .env (файл должен лежать в корне проекта)
load_dotenv()

API_TOKEN = os.getenv("YOUGILE_API_TOKEN")
BASE_URL = os.getenv("API_BASE_URL", "https://ru.yougile.com/api-v2")
