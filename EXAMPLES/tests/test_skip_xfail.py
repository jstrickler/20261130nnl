import sys
import pytest

def test_one():  # Normal test -- no skipping or failing
    assert True

# Uncondition skip
@pytest.mark.skip(reason="can not currently test")
def test_two():
    assert True

# Skip this test if current platform is not Windows
@pytest.mark.skipif(
    sys.platform != 'win32', 
    reason="only implemented on Windows"
)
def test_three():
    assert True

# Skip this test if current platform is not Mac
@pytest.mark.skipif(
    sys.platform != 'darwin', 
    reason="only implemented on Mac"
)
def test_four():
    assert True

# Skip this test if current platform is not Linux
@pytest.mark.skipif(
    not sys.platform.startswith('linux'), 
    reason="only implemented on Linux"
)
def test_five():
    assert True

@pytest.mark.xfail
def test_six():
    assert False

@pytest.mark.xfail
def test_seven():
    assert True
