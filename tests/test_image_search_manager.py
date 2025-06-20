from image_search_manager import ImageSearchManager
import pytest
from json_index_storage import JSONIndexStorage


@pytest.fixture
def manager():
    storage = JSONIndexStorage()
    manager = ImageSearchManager(storage)
    manager.index.database = {}
    manager.index.save_database = lambda: None

    return manager


def test_add_image(manager, monkeypatch):
    monkeypatch.setattr(
        "image_search_manager.detect_objects",
        lambda path: {"car", "person"}
    )

    manager.add_image("example_images/image1.jpg")

    assert "example_images/image1.jpg" in manager.index.database
    assert manager.index.database["example_images/image1.jpg"] == {
        "car", "person"}


def test_find_similar(manager, monkeypatch):
    mock_labels = {
        "example_images/image1.jpg": {"car", "person"},
        "example_images/image2.jpg": {"car"},
        "example_images/image3.jpg": {"person"},
        "example_images/query.jpg": {"car", "person"},
    }

    # Patch detect_objects and imread
    monkeypatch.setattr(
        "image_search_manager.detect_objects", lambda path: mock_labels[path])

    for path in list(mock_labels.keys())[:-1]:
        manager.add_image(path)

    # Find top 2 similar images to query.jpg
    similar_images = manager.find_similar("example_images/query.jpg", k=2)

    assert similar_images == [
        "example_images/image1.jpg", "example_images/image2.jpg"]


def test_search(manager, monkeypatch):
    mock_labels = {
        "example_images/image1.jpg": {"car", "person"},
        "example_images/image2.jpg": {"car"},
        "example_images/image3.jpg": {"person"},
        "example_images/image4.jpg": {"bicycle", "person"},
    }
    # Patch detect_objects and imread
    monkeypatch.setattr(
        "image_search_manager.detect_objects", lambda path: mock_labels[path])

    # Add images to manager
    for path in mock_labels:
        manager.add_image(path)

    # Search for images matching all terms
    matched_images = manager.search(["car", "person"], match_all=True)
    assert matched_images == ["example_images/image1.jpg"]

    # Search for images matching any term
    matched_images_some = manager.search(["car", "person"], match_all=False)
    assert sorted(matched_images_some) == sorted(mock_labels.keys())
