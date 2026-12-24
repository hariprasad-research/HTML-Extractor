
import requests
from urllib.parse import urlparse


def fetch_webpage(url):
    """Download HTML content from a webpage."""

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed_url = urlparse(url)

    if not parsed_url.netloc:
        raise ValueError("Invalid URL. Please enter a valid website URL.")

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        if "html" not in response.headers.get("Content-Type", "").lower():
            raise ValueError("The URL does not return an HTML webpage.")

        response.encoding = response.apparent_encoding

        return response.text

    except requests.exceptions.Timeout:
        raise Exception("Website request timed out.")

    except requests.exceptions.ConnectionError:
        raise Exception("Unable to connect to the website.")

    except requests.exceptions.HTTPError as error:
        raise Exception(f"HTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        raise Exception(f"Download failed: {error}")
