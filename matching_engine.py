"""
Matching Engine
This module provides functionality to find similar images based on their labels.
"""
import numpy as np
from object_detector import ALL_LABELS


def encode_labels(labels: set[str]) -> np.ndarray:
    """
    Convert a label set to a binary vector based on ALL_LABELS.
    """
    return np.array([1 if label in labels else 0 for label in ALL_LABELS.values()])


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Calculate the cosine similarity between two vectors.
    """
    dot_product = np.dot(vec1, vec2)
    norm_product = np.linalg.norm(vec1) * np.linalg.norm(vec2)
    return dot_product / norm_product if norm_product != 0 else 0.0


def find_similar_images(image_labels: set[str], database: dict[str, set[str]], k: int) -> list[tuple[str, float]]:
    """
    Find the top k most similar images in the database based on their labels.

    :param image_labels: Labels of the input image.
    :param database: A dictionary where keys are image paths and values are sets of labels.
    :param k: Number of top similar images to return.
    :return: A list of tuples containing image paths and their similarity scores, sorted by score.
    """
    input_vector = encode_labels(image_labels)
    results = []

    for path, labels in database.items():
        vector = encode_labels(labels)
        score = cosine_similarity(input_vector, vector)
        results.append((path, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results[:k]
