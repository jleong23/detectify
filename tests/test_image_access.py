import pytest
from image_access import load_image
import numpy as np

"""
Please run test as follows: 
`export PYTHONPATH="."`
`pytest tests/test_image_search_manager.py`
"""


@pytest.fixture
def image_path():
    return "example_images/image1.jpg"


@pytest.fixture
def invalid_image_path():
    return "example_images/image8.jpg"


@pytest.fixture
def unsupported_format_path(tmp_path):
    fake_file = tmp_path / "fake_image.txt"
    return str(fake_file)


def test_load_image_path(image_path):
    result = load_image(image_path)
    assert isinstance(result, np.ndarray)
    assert result.size > 0


def test_load_nonexist_image(invalid_image_path):
    result = load_image(invalid_image_path)
    assert result is None


def test_load_unsupported_format(unsupported_format_path):
    result = load_image(unsupported_format_path)
    assert result is None
