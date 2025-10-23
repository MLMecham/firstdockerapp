# functions/load_image.py
import streamlit as st
from PIL import Image
import os

@st.cache_data
def load_pokemon_image(image_path: str):
    """
    Load a Pokemon image from the pokemon_images folder.
    If the image doesn't exist or is None, use default.png.

    Args:
        image_path (str): Path from database (e.g., "images/25.png")

    Returns:
        PIL.Image.Image: Image object ready for st.image()
    """
    # Base path of the frontend folder
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    images_folder = os.path.join(base_path, "pokemon_images")

    # Default placeholder
    default_image_path = os.path.join(images_folder, "default.png")

    if not image_path:
        full_path = default_image_path
    else:
        # Grab the filename only (after the slash)
        filename = os.path.basename(image_path)
        full_path = os.path.join(images_folder, filename)
        if not os.path.exists(full_path):
            full_path = default_image_path

    try:
        return Image.open(full_path)
    except Exception as e:
        print(f"Error loading image {full_path}: {e}")
        return Image.open(default_image_path)
