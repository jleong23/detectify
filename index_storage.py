"""
index_storage.py

Implements the abstract class IndexStorage
"""
from abc import ABC, abstractmethod
from typing import Dict, Set


class IndexStorage(ABC):
    """
    An abstract class for storage. 
    """
    @abstractmethod
    def load_database(self) -> Dict[str, Set[str]]:
        """
        Load and return image label from storage.

        :return: Dictionary mapping image paths to sets of labels.
        """
        pass

    @abstractmethod
    def save_database(self, db: Dict[str, Set[str]]) -> None:
        """
        Save image labels database to storage.

        :param db: Dictionary mapping image paths to sets of labels.
        """
        pass
