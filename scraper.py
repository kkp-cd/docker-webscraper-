# we can replace the URL with any real estate site that allows scraping.
import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin
from PIL import Image
from io import BytesIO


URL = "https://unsplash.com/s/photos/apartment"  # replace with a real estate site if allowed
SAVE_DIR = "images"

# Create folder if not exists
os.makedirs(SAVE_DIR, exist_ok=True)

# Fetch the page
response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")


# Find all image tags (only take first 10)
images = soup.find_all("img")[:10]

for idx, img in enumerate(images):
    img_url = urljoin(URL, img["src"])

    # Download raw image bytes
    img_data = requests.get(img_url).content

    try:
        # Open with Pillow, convert to RGB (JPEG doesn’t support transparency)
        image = Image.open(BytesIO(img_data)).convert("RGB")

        # Save as JPEG
        file_path = os.path.join(SAVE_DIR, f"property_{idx+1}.jpg")
        image.save(file_path, "JPEG")

        print(f"Saved: {file_path}")
    except Exception as e:
        print(f"Skipping {img_url}: {e}")
