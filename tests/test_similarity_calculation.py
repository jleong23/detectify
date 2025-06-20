from similarity_calculation import CosineSimilarity
from object_detector import ALL_LABELS
import pytest


def test_cosine_similarity_basic():
    calc = CosineSimilarity(ALL_LABELS)

    labels1 = {"car", "person"}
    assert calc.calculate_similarity(labels1, labels1) == pytest.approx(1.0)

    labels2 = {"car"}
    similarity = calc.calculate_similarity(labels1, labels2)
    assert 0 < similarity < 1

    labels3 = {"dog"}
    assert calc.calculate_similarity(labels1, labels3) == 0.0

    assert calc.calculate_similarity(set(), set()) == 0.0
