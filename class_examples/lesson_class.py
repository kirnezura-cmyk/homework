from loguru import logger
import requests
import json

class JsonFetcher:
    def __init__(self, user_agent="Python-JsonFetcher/1.0"):
        # Set the User-Agent header for all requests made by this instance
        self.headers = {
            "User-Agent": user_agent,
            "Accept": "application/json"
        }
        self.header_response = None

    def fetch(self, url):
        response = requests.get(url, headers=self.headers, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        self.header_response = response.headers
        return self.header_response

# --- Example Usage ---
if __name__ == "__main__":

    fetcher = JsonFetcher()
    data = fetcher.fetch("https://httpbin.org")
    print(fetcher.header_response)

    fetcher2 = JsonFetcher()
    data = fetcher2.fetch("https://www.w3schools.com/")
    print(fetcher2.header_response)