from index_access import IndexAccess
import pytest
from index_storage import IndexStorage


class InMemoryStorage(IndexStorage):
    """
    A mock in-memory storage for testing
    """

    def __init__(self):
        self._db = {}

    def load_database(self):
        return self._db.copy()

    def save_database(self, db):
        self._db = db.copy()


@pytest.fixture
def index():
    storage = InMemoryStorage()
    return IndexAccess(storage)


def test_add_image(index):
    index.add_image("image1.jpg", {"chair", "dining table"})
    assert index.get_labels("image1.jpg") == {"chair", "dining table"}

    index.add_image("image2.jpg", {"car", "person", "truck"})
    assert index.get_labels("image2.jpg") == {"car", "person", "truck"}


def test_get_labels(index):
    index.add_image("image1.jpg", {"chair", "dining table"})
    index.add_image("image2.jpg", {"car", "person", "truck"})

    assert index.get_labels("image1.jpg") == {"chair", "dining table"}
    assert index.get_labels("image2.jpg") == {"car", "person", "truck"}
    assert index.get_labels("non_existent.jpg") == set()


def test_get_all_images(index):
    index.add_image("image1.jpg", {"chair", "dining table"})
    index.add_image("image2.jpg", {"car", "person", "truck"})

    all_images = index.get_all_images()
    assert len(all_images) == 2
    assert all_images["image1.jpg"] == {"chair", "dining table"}
    assert all_images["image2.jpg"] == {"car", "person", "truck"}
