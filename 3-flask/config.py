import os

SERVICE_NAME = os.getenv("SERVICE_NAME", "Prod API")
ENV = os.getenv("ENV", "dev")
VERSION = os.getenv("VERSION", "v1")

