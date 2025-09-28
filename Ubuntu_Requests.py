import requests
import os
from urllib.parse import urlparse
import hashlib


def fetch_and_save_image(url):

    try:
       
        os.makedirs("Fetched_Images", exist_ok=True)

        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  

     
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping: URL does not appear to be an image (Content-Type: {content_type})")
            return None

      
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "downloaded_image.jpg"

       
        content_hash = hashlib.md5(response.content).hexdigest()
        filename = f"{content_hash[:8]}_{filename}"

        filepath = os.path.join("Fetched_Images", filename)

        
        if os.path.exists(filepath):
            print(f"✓ Already exists: {filename} (skipped)")
            return filename

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filename

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")
    return None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (separate with spaces): ").split()

    if not urls:
        print("✗ No URLs provided. Exiting.")
        return

    for url in urls:
        fetch_and_save_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
