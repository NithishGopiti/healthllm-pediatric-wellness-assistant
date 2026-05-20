from dotenv import load_dotenv
import os

load_dotenv("healthllm_environment.env")

class HealthLLMSettings:

    MYSQL_HOST = os.getenv("MYSQL_HOST")
    MYSQL_PORT = os.getenv("MYSQL_PORT")
    MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")

    MYSQL_USER = os.getenv("MYSQL_USER")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")

    REDIS_HOST = os.getenv("REDIS_HOST")
    REDIS_PORT = os.getenv("REDIS_PORT")

    MODEL_NAME = os.getenv("MODEL_NAME")

    API_PORT = int(os.getenv("API_PORT", 8060))

healthllm_settings = HealthLLMSettings()
