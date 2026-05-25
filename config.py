from dotenv import load_dotenv
import os

load_dotenv()

class Config:

    APP_NAME = os.getenv("APP_NAME")
    PORT = os.getenv("PORT")
    DATABASE_URL = os.getenv("DATABASE_URL")
    API_KEY = os.getenv("API_KEY")

    @staticmethod
    def validate():

        required = [
            "APP_NAME",
            "PORT",
            "DATABASE_URL",
            "API_KEY"
        ]

        missing = []

        for key in required:
            if not os.getenv(key):
                missing.append(key)

        if missing:
            raise Exception(
                f"Missing configuration keys: {', '.join(missing)}"
            )

        print("All configurations loaded successfully!")