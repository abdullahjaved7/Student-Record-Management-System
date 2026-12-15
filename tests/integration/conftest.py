import pytest
import storage


@pytest.fixture
def temporary_storage(tmp_path, monkeypatch):
    file_path = tmp_path / "test_data.json"
    monkeypatch.setattr(storage, "DATA_FILE", file_path)
    return file_path
