import pytest

@pytest.fixture(scope="module")
def moduleClass():
    print("I'm the module BaseClass!")
    return "Pass"

@pytest.fixture(scope="function")
def module2Class():
    print("I'm the module 2 Class 1st time!")
    yield #pause execution
    print("I'm the module 2 Class 2nd time!")

def test_firstTest(moduleClass, module2Class):
    print("This is the 1st test") #First will execute pre-conditions and this test case and then return to post-condition
    assert moduleClass == "Pass"

def test_secondTest(moduleClass, module2Class):
    print("This is the 2nd test") #First will execute pre-conditions and this test case and then return to post-condition