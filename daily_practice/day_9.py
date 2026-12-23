#import pytest
#@pytest.mark.parametrize("number,expected",[
#    (2, True),
#    (4, True),
#    (7, False),
#    (10, True),
#    
#])
#def test_is_even(number,expected):
#    assert (number % 2 == 0 ) ==  expected
import time
def test_slow1():
    time.sleep(2)
    assert True
def test_slow2():
    time.sleep(2)
    assert True
def test_slow3():
    time.sleep(2)
    assert True
def test_slow4():
    time.sleep(2)
    assert True
def test_slow5():
    time.sleep(2)
    assert True
def test_slow6():
    time.sleep(2)
    assert True
def test_slow7():
    time.sleep(2)
    assert True
def test_slow8():
    time.sleep(2)
    assert True