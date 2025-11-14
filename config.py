import os

class Config:
    # Daraja API
    CONSUMER_KEY = os.environ.get("CONSUMER_KEY")
    CONSUMER_SECRET = os.environ.get("CONSUMER_SECRET")
    SHORTCODE = os.environ.get("SHORTCODE")
    PASSKEY = os.environ.get("PASSKEY")
    CALLBACK_URL = os.environ.get("CALLBACK_URL")

    # PostgreSQL
    DATABASE_URL = os.environ.get("DATABASE_URL")
    # postgresql://mpesa_database_itda_user:2Z628W9Arya4ErzWd4izXo4np9TViRv8@dpg-d4be5semcj7s73fehtdg-a.oregon-postgres.render.com/mpesa_database_itda
