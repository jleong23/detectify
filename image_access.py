"""
Module for loading images using matplotlib.
This module provides a function to load an image from a specified file path"""

import matplotlib.image as mpimg  # Import image readiing module


def load_image(image_path):
    """
    Load an image from the given path.

    :param image_path: Image file path to the image you want to lead.
    :return: Returns image as a numpy array if successful. Else, returns None.
    """
    try:
        # Read image
        image = mpimg.imread(image_path)
        return image
    except FileNotFoundError:
        print(f"File not found: {image_path}")
    except OSError as e:
        print(f"Error reading file {image_path}: {e}")
    return None
