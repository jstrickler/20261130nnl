import pytest

# these marks are configured in pytest.ini

@pytest.mark.slow  # Mark with label slow
def test_one():
    assert 1

@pytest.mark.net
@pytest.mark.db
def test_two():
    assert 1

@pytest.mark.slow
def test_three():
    assert 1

@pytest.mark.external
@pytest.mark.db
def test_four():
    assert 1

if __name__ == "__main__":
    pytest.main(["-v", __file__])