from abc import ABC, abstractmethod
from typing import Dict, Set


class IndexStorage(ABC):
    @abstractmethod
    def load_database(self) -> Dict[str, Set[str]]:
        pass

    @abstractmethod
    def save_database(self, db: Dict[str, Set[str]]) -> None:
        pass
