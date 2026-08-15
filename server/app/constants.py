import os

MODE = os.getenv("MODE", "dev")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/howmuch",
)
