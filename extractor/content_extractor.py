
from bs4 import BeautifulSoup
from bs4.element import Tag


UNWANTED_TAGS = [
    "script",
    "style",
    "noscript",
    "iframe",
    "nav",
    "footer",
    "header",
    "aside",
    "form",
    "button",
    "input",
    "select",
    "textarea",
    "svg",
    "canvas"
]

UNWANTED_KEYWORDS = [
    "advertisement",
    "cookie",
    "popup",
    "modal",
    "sidebar",
    "navigation",
    "social-share",
    "newsletter",
    "breadcrumb",
    "comment",
    "related-post",
    "related-article"
]

CONTENT_TAGS = [
    "article",
    "main",
    "section"
]


def remove_unwanted_content(soup):

    # Remove unwanted HTML tags
    for tag in soup.find_all(UNWANTED_TAGS):
        tag.decompose()

    # Remove elements identified by class or ID
    for tag in soup.find_all(True):

        identifier = " ".join(
            tag.get("class", [])
        )

        identifier += " " + str(tag.get("id", ""))

        identifier = identifier.lower()

        if any(word in identifier for word in UNWANTED_KEYWORDS):
            tag.decompose()

    return soup


def find_main_content(soup):

    # First preference: semantic content elements
    for tag_name in CONTENT_TAGS:
        candidate = soup.find(tag_name)

        if candidate and len(candidate.get_text(strip=True)) > 100:
            return candidate

    # Second preference: score candidate containers
    candidates = soup.find_all(["div", "section"])

    best_candidate = None
    best_score = 0

    for candidate in candidates:

        text = candidate.get_text(" ", strip=True)

        if len(text) < 100:
            continue

        paragraphs = candidate.find_all("p")

        score = len(text)
        score += len(paragraphs) * 100

        score -= len(candidate.find_all("a")) * 5

        if score > best_score:
            best_score = score
            best_candidate = candidate

    if best_candidate:
        return best_candidate

    # Final fallback
    return soup.body or soup


def extract_content(html):

    soup = BeautifulSoup(html, "html.parser")

    # Remove unnecessary content
    soup = remove_unwanted_content(soup)

    # Extract main content
    main_content = find_main_content(soup)

    # Create clean HTML document
    clean_soup = BeautifulSoup(
        "<!DOCTYPE html><html><head></head><body></body></html>",
        "html.parser"
    )

    # Preserve page title
    title = soup.title.string if soup.title and soup.title.string else "Extracted Content"

    title_tag = clean_soup.new_tag("title")
    title_tag.string = title

    clean_soup.head.append(title_tag)

    # Preserve useful content
    for element in list(main_content.contents):
        clean_soup.body.append(element)

    return clean_soup.prettify()
