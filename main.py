
import os
import re
from urllib.parse import urlparse

from fetcher.webpage_fetcher import fetch_webpage
from extractor.content_extractor import extract_content


# Output directories
ORIGINAL_DIR = "output/original"
EXTRACTED_DIR = "output/extracted"


def create_directories():

    os.makedirs(ORIGINAL_DIR, exist_ok=True)
    os.makedirs(EXTRACTED_DIR, exist_ok=True)


def generate_filename(url):

    parsed = urlparse(url)

    name = parsed.netloc + parsed.path

    name = re.sub(r"[^a-zA-Z0-9]+", "_", name)
    name = name.strip("_").lower()

    if not name:
        name = "website"

    return name[:100]


def main():

    print("=" * 50)
    print("          PYTHON HTML EXTRACTOR")
    print("=" * 50)

    create_directories()

    url = input("\nEnter Website URL: ").strip()

    if not url:
        print("Error: URL cannot be empty.")
        return

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    filename = generate_filename(url)

    original_path = os.path.join(
        ORIGINAL_DIR,
        filename + ".html"
    )

    extracted_path = os.path.join(
        EXTRACTED_DIR,
        filename + "_clean.html"
    )

    try:

        print("\n[1/3] Downloading webpage...")

        original_html = fetch_webpage(url)

        with open(original_path, "w", encoding="utf-8") as file:
            file.write(original_html)

        print("[SUCCESS] Original HTML saved.")

        print("\n[2/3] Extracting main content...")

        clean_html = extract_content(original_html)

        print("\n[3/3] Saving extracted HTML...")

        with open(extracted_path, "w", encoding="utf-8") as file:
            file.write(clean_html)

        print("\n" + "=" * 50)
        print("          EXTRACTION COMPLETED")
        print("=" * 50)

        print(f"\nOriginal HTML : {original_path}")
        print(f"Clean HTML    : {extracted_path}")

        print("\nYour webpage content has been extracted!")

    except Exception as error:

        print("\n[ERROR]", error)


if __name__ == "__main__":
    main()
