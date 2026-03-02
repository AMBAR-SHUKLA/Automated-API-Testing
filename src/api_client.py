"""
API Client - Shared helper for making API requests in tests.
Configure BASE_URL in your .env file or environment variables.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
API_KEY = os.getenv("API_KEY", "")


class APIClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        if API_KEY:
            self.session.headers.update({"Authorization": f"Bearer {API_KEY}"})

    def get(self, endpoint: str, **kwargs):
        return self.session.get(f"{self.base_url}{endpoint}", **kwargs)

    def post(self, endpoint: str, data: dict = None, **kwargs):
        return self.session.post(f"{self.base_url}{endpoint}", json=data, **kwargs)

    def put(self, endpoint: str, data: dict = None, **kwargs):
        return self.session.put(f"{self.base_url}{endpoint}", json=data, **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self.session.delete(f"{self.base_url}{endpoint}", **kwargs)
