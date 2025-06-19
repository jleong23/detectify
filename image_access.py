"""
image_access.py

This module provides functionality to load images from a specified file path.
"""

import matplotlib.image as mpimg  # Import image reading module


def load_image(image_path: str):
    """
    Load an image from the given path.

    :param image_path: Path to the image file.
    :return: Returns image as a numpy array if successful loaded. Else, returns None.
    """
    try:
        # Read image file
        image = mpimg.imread(image_path)
        return image
    except FileNotFoundError:
        # Handle case where file does not exist
        print(f"File not found: {image_path}")
    except OSError as e:
        # Handle other errors such as unsupported file format
        print(f"Error reading file {image_path}: {e}")

    return None
