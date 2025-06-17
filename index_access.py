"""
index_access.py
A module for managing persistent storage of image labels using a JSON file."""
import os
import json
from typing import Dict, Set


class IndexAccess:
    """
      Handles persistent storage of image labels using JSON file.
    """

    def __init__(self, db_file="image_index.json"):
        """ 
        Initialize the IndexAccess with specified database file.

        :param db_file: Path to the JSON file where image labels are stored.
        """
        self.db_file = db_file
        # Load existing database or create a new one if it doesn't exist.
        self.database = self.load_database()

    def load_database(self) -> Dict[str, Set[str]]:
        """
        Load database from JSON file.
        Each key is an image path and the value is a set of labels associated with that image.

        :return: A dictionary where keys are image paths and values are sets of labels. 
        """
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, 'r', encoding='utf-8') as f:
                    raw_data = json.load(f)

                    # Convert lists to sets for each image path
                    return {path: set(labels) for path, labels in raw_data.items()}

            except json.JSONDecodeError as e:
                print(f"Error loading database: {e}")
        return {}

    def save_database(self) -> None:
        """
        Save the current in-memory database to the JSON file.
        Converts sets to lists for JSON.
        """
        try:
            with open(self.db_file, 'w', encoding='utf-8') as f:
                json.dump({path: list(labels)
                          for path, labels in self.database.items()},
                          f,
                          indent=2)
        except OSError as e:
            print(f"Error saving database: {e}")

    def add_image(self, image_path: str, labels: set[str]):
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
