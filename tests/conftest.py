import os

# main.py creates the Gemini client on import, and it needs an API key.
# Tests never call the real API, so a fake key is enough.
os.environ.setdefault("GEMINI_API_KEY", "test-key")
