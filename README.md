
# Python HTML Extractor

A Python 3 application that downloads webpages and extracts their main HTML content.

## Features

- URL-based webpage downloading
- Original HTML backup
- Unwanted HTML element removal
- Main content extraction
- Clean HTML output
- Automatic output folder creation

## Requirements

- Python 3.9+
- requests
- beautifulsoup4

## Installation

pip install requests beautifulsoup4

## Run

python main.py

## Input Example

https://example.com

## Output

output/
    original/
        example_com.html

    extracted/
        example_com_clean.html
