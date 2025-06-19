"""
json_index_storage.py

Implements IndexStorage interfaces.
"""
import os
import json
from typing import Dict, Set
from index_storage import IndexStorage


class JSONIndexStorage(IndexStorage):
    """
    A implementation of IndexStorage that pass in image label data in a JSON file on local filesystem.
    """

    def __init__(self, db_file="image_index.json"):
        self.db_file = db_file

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

    def save_database(self, db: Dict[str, Set[str]]) -> None:
        """
        Save the current in-memory database to the JSON file.
        Converts sets to lists for JSON.
        """
        try:
            with open(self.db_file, 'w', encoding='utf-8') as f:
                json.dump({path: list(labels)
                          for path, labels in db.items()},
                          f,
                          indent=2)
        except OSError as e:
            print(f"Error saving database: {e}")
