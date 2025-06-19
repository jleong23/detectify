"""
index_access.py
A module for managing persistent storage of image labels using a JSON file.
"""

from typing import Dict, Set
from index_storage import IndexStorage


class IndexAccess:
    """
      Handles persistent storage of image labels using JSON file.
    """

    def __init__(self, storage: IndexStorage):
        """ 
        Initialize the IndexAccess with specified database file.

        :param db_file: Path to the JSON file where image labels are stored.
        """
        self.storage = storage
        # Load existing database or create a new one if it doesn't exist.
        self.database: Dict[str, Set[str]] = self.storage.load_database()

    def save_database(self) -> None:
        self.storage.save_database(self.database)

    def add_image(self, image_path: str, labels: set[str]) -> None:
        """
        Add an image with its associated labels to the database, or update existing labels.

        :param image_path: Path to the image file.
        :param labels: A set of labels to associate with the image.
        """
        if self.database.get(image_path) != labels:
            self.database[image_path] = set(labels)
            # Save to disk immediately after adding or updating.
            self.save_database()

    def get_labels(self, image_path: str) -> set[str]:
        """
          Get labels for a given image.

          :param image_path: Path to the image file.
          :return: A set of labels associated with the image, 
                   or an empty set if no labels are found.
        """
        return self.database.get(image_path, set())

    def get_all_images(self) -> Dict[str, Set[str]]:
        """
          Get all images in the database.

          :return: Dictionary mapping image paths to label sets.
        """
        return self.database
