import os

SERVICE_NAME = os.getenv("SERVICE_NAME", "Config API")
ENV = os.getenv("ENV", "dev")
DEBUG = os.getenv("DEBUG", "false")

