import os
import json
import pytest
from json_index_storage import JSONIndexStorage


@pytest.fixture
def db_file(tmp_path):
    return tmp_path / "test_db.json"


def test_save_and_load_database(db_file):
    storage = JSONIndexStorage(str(db_file))
    test_data = {
        "image1.jpg": {"chair", "dining table"},
        "image2.jpg": {"car", "person", "truck"},
    }

    storage.save_database(test_data)
    loaded_data = storage.load_database()

    assert loaded_data == test_data


def test_load_invalid_file(tmp_path):
    invalid_file = tmp_path / "fake_file.json"
    storage = JSONIndexStorage(str(invalid_file))
    data = storage.load_database()
    assert data == {}


def test_load_malformed_json(db_file):
    with open(db_file, 'w', encoding='utf-8') as f:
        f.write("{ this is not valid JSON ")

    storage = JSONIndexStorage(str(db_file))
    data = storage.load_database()

    # Should print error and return empty dict
    assert data == {}
