from abc import ABC, abstractmethod
import numpy as np
from typing import Set
from object_detector import ALL_LABELS


class SimilarityCalculation(ABC):
    @abstractmethod
    def calculate_similarity(self, label1: Set[str], label2: Set[str]) -> float:
        pass


class CosineSimilarity(SimilarityCalculation):
    def __init__(self, all_labels: dict[int, str]):
        self.all_labels = all_labels

    def encode_labels(self, labels: set[str]) -> np.ndarray:
        """
        Convert a label set to a binary vector based on ALL_LABELS.
        """
        sorted_labels = sorted(self.all_labels.values())
        return np.array([1 if label in labels else 0 for label in sorted_labels])

    def calculate_similarity(self, label1: Set[str], label2: Set[str]) -> float:
        """
        Calculate the cosine similarity between two vectors.
        """
        vec1 = self.encode_labels(label1)
        vec2 = self.encode_labels(label2)

        dot_product = np.dot(vec1, vec2)
        norm_product = np.linalg.norm(vec1) * np.linalg.norm(vec2)
        return dot_product / norm_product if norm_product != 0 else 0.0
