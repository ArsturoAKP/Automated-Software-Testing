import pytest

@pytest.marker.nonexistent_marker
def test_bad_marker():
    assert True