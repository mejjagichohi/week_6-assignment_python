import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """
    Fetch an image from the given URL and save it in the Fetched_Images directory.
    Returns the saved file path if successful, otherwise None.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with a timeout
        response = requests.get(https://images.pexels.com/photos/31731890/pexels-photo-31731890.jpeg, timeout=10)
        response.raise_for_status()  # raise error for bad status codes

        # Extract filename from URL or assign a default one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Save the image in binary mode
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")
    return None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get URL from user
    url = input("Please enter the image URL: ")

    # Attempt to fetch and save the image
    saved_file = fetch_image(url)

    if saved_file:
        print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
