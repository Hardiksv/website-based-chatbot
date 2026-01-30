import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def fetch_website_content(url: str) -> dict:
    """
    Fetches and cleans main textual content from a website URL.

    Returns:
    {
        "title": str,
        "text": str,
        "source_url": str
    }
    """

    # 1. Basic URL validation
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("Invalid URL")

    # 2. Headers to avoid 403 blocking
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    # 3. Fetch HTML
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except Exception as e:
        raise RuntimeError(f"Failed to fetch URL: {e}")

    # 4. Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 5. Remove unwanted tags
    for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
        tag.decompose()

    # 6. Get title
    title = soup.title.string.strip() if soup.title else "No Title"

    # 7. Extract visible text
    text = soup.get_text(separator=" ")

    # 8. Clean text
    lines = [line.strip() for line in text.splitlines()]
    chunks = [line for line in lines if line]
    cleaned_text = " ".join(chunks)

    if len(cleaned_text) < 200:
        raise ValueError("Website content too small or not useful")

    return {
        "title": title,
        "text": cleaned_text,
        "source_url": url
    }
