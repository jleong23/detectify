import pytest
from image_access import load_image
import numpy as np


@pytest.fixture
def image_path():
    return "example_images/image1.jpg"


@pytest.fixture
def nonexist_image_path():
    return "example_images/image8.jpg"


def test_load_image_path(image_path):
    result = load_image(image_path)
    assert isinstance(result, np.ndarray)
    assert result.size > 0


def test_load_nonexist_image(nonexist_image_path):
    result = load_image(nonexist_image_path)
    assert result is None
