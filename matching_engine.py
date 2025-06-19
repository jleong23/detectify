"""
matching_engine.py 

This module provides functionality to find similar images based on their labels using a similarity calculation.
"""
import numpy as np
from object_detector import ALL_LABELS
from similarity_calculation import ISimilarityCalculator
from typing import List, Tuple


def find_similar_images(image_labels: set[str], database: dict[str, set[str]], k: int, calculation: ISimilarityCalculator, exclude_path: str) -> List[Tuple[str, float]]:
    """
    Find the top k most similar images in the database based on their labels.

    :param image_labels: Labels of the input image.
    :param database: A dictionary where keys are image paths and values are sets of labels.
    :param k: Number of top similar images to return.
    :param exclude_path: Remove the input image label itself.
    :return: A list of tuples containing image paths and their similarity scores, sorted by score.
    """
    if not database:
        return []

    results = []
    for path, labels in database.items():
        if path == exclude_path:
            continue
        score = calculation.calculate_similarity(image_labels, labels)
        results.append((path, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results[:k]
