# by convention every pytest starts with test_
# Every of pytest start as a function
# k stands for method name execution and -s for output in console
# you can run specific file with py.test <filename>
#you can mark (tag) tests @pytest.mark.skip
#@pytest.mark.xfail
#fixtures are used as setup and teardown methods for test cases -conftest file to generalize
# fixtures and make it available all testcases
import pytest


def test_firsttest():
    print('hello world')


def test_secondtest():
    print('how are you?')


@pytest.mark.smoketest
def test_retest():
    message = "Testing smoke test"
    assert message == "Testing smoke test"
