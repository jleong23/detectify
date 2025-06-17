import pytest
from object_detector import detect_objects


def test_detect_objects():
    labels = detect_objects("example_images/image1.jpg")
    assert isinstance(labels, set)
