import pytest
from spamlib.spam import Spam

@pytest.fixture
def colors():
    return ['pink', 'orange', 'purple', 'green']

@pytest.fixture
def teardown():
    print("\n****** SETUP BEFORE TEST ******")
    yield "tearing down"
    print("\n******* TEARDOWN AFTER TEST *******")


def test_beforeafter(teardown, colors):
    assert teardown == "tearing down"
    assert 'green' in colors

