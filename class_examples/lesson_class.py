import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from loguru import logger

class HttpBinParser:

    def __init__(self,
                 base_url: str = "https://httpbin.org"):
        self.base_url = base_url.rstrip("/")
    
    def get_json(self, endpoint: str) -> dict | None:
        """Fetches JSON from a specific httpbin.org endpoint."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        # Adding a User-Agent header is good practice for web requests
        req = Request(url, headers={"User-Agent": "Python-JsonFetcher/1.0"})
        
        try:
          with urlopen(req) as response:
            raw_data = response.read().decode("utf-8")
            return json.loads(raw_data)
        
        except HTTPError as e:
          if e.code == 429:
            retry_after = e.headers.get("Retry-After", "a few")
            logger.info(f"Rate limit exceeded. Try again in {retry_after} seconds.")
          else:
            logger.info(f"HTTP Error: {e.code} - {e.reason}")
        except URLError as e:
          logger.info(f"URL Error: {e.reason}")
        except json.JSONDecodeError:
          logger.info("The endpoint did not return valid JSON.")
        
        return None


# --- Example Usage ---
if __name__ == "__main__":
    parser = HttpBinParser(base_url="https://httpbin.org")
    
    # 1. Fetch sample JSON data from /json
    sample_data = parser.get_json("/json")
    if sample_data:
        title = sample_data.get("slideshow", {}).get("title")
        logger.info("Slideshow Title:", title)
    
    # 2. Fetch request headers from /headers
    headers_data = parser.get_json("/headers")
    if headers_data:
        logger.info("Detected User-Agent:", headers_data.get("headers", {}).get("User-Agent"))