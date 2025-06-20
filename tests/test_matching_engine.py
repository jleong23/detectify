import numpy as np
import pytest
from similarity_calculation import CosineSimilarity
from object_detector import ALL_LABELS
from matching_engine import find_similar_images


@pytest.fixture
def sample_database():
    return {
        "image1.jpg": {"chair", "dining table"},
        "image2.jpg": {"car", "person", "truck"},
    }


def test_find_simmilar_images(sample_database):
    calculator = CosineSimilarity(ALL_LABELS)
    image_labels = {"chair", "dining table"}
    results = find_similar_images(
        image_labels,
        sample_database,
        k=2,
        calculation=calculator,
        exclude_path="image.jpg"
    )

    assert len(results) == 2
    assert results[0][0] == "image1.jpg"
    assert results[0][1] > results[1][1]
    assert all(0.0 <= score <= 1.0 for _, score in results)
