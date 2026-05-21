import pytest

@pytest.fixture()
def setup():
    print("I will run before test execution")

    yield

    print("I will run after test execution")


def test_example(setup):
    print("I am executing test")
    assert True

