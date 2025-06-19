import numpy as np
import pytest
from matching_engine import encode_labels, cosine_similarity, find_similar_images
from object_detector import ALL_LABELS


@pytest.fixture
def sample_database():
    return {
        "image"
    }
