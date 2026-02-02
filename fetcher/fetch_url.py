import requests
from config.logger import logger

def fetch_url(url: str, timeout: int = 10) -> str:
    try:
        logger.info(f"Fetching URL: {url}")

        response = requests.get(
            url,
            timeout=timeout,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Content-Type: {response.headers.get('Content-Type')}")

        if response.status_code != 200:
            raise Exception(f"Status code {response.status_code}")

        return response.text

    except Exception as e:
        logger.error("Fetch failed")
        raise Exception(f"Fetch failed: {str(e)}")
