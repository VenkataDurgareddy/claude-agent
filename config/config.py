import os

class Config:
    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.model = "claude-opus-4-6"
        self.temperature = 0.7

        if not self.api_key:
            raise RuntimeError("API_KEY not set")
