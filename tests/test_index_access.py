import json
import os
from index_access import IndexAccess


def test_add_image(tmp_path):
    index = IndexAccess(tmp_path / "test_index.json")

    index.add_image("image1.jpg", {"chair", "dining table"})
    assert index.get_labels("image1.jpg") == {"chair", "dining table"}

    index.add_image("image2.jpg", {"car", "person", "truck"})
    assert index.get_labels("image2.jpg") == {"car", "person", "truck"}


def test_get_labels(tmp_path):
    index = IndexAccess(tmp_path / "test_index.json")

    index.add_image("image1.jpg", {"chair", "dining table"})
    index.add_image("image2.jpg", {"car", "person", "truck"})

    assert index.get_labels("image1.jpg") == {"chair", "dining table"}
    assert index.get_labels("image2.jpg") == {"car", "person", "truck"}
    assert index.get_labels("non_existent.jpg") == set()


def test_get_all_images(tmp_path):
    index = IndexAccess(tmp_path / "test_index.json")

    index.add_image("image1.jpg", {"chair", "dining table"})
    index.add_image("image2.jpg", {"car", "person", "truck"})

    all_images = index.get_all_images()
    assert len(all_images) == 2
    assert all_images["image1.jpg"] == {"chair", "dining table"}
    assert all_images["image2.jpg"] == {"car", "person", "truck"}
