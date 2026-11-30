import pytest
from spamlib.spam import Spam

@pytest.fixture
def colors():
    return ['pink', 'orange', 'purple', 'green']

@pytest.fixture
def teardown():
    yield None
    print("\n******* TEARDOWN AFTER TEST *******")


def test_beforeafter(teardown, colors):
    assert 'green' in colors

