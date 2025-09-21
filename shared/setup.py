#shared/setup.py
from setuptools import setup, find_packages

setup(
    name="shopstream_shared",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pydantic",
        "sqlalchemy",
        "asyncpg",
        "aioredis",
        # ... інші залежності, які у всіх сервісах
    ],
)