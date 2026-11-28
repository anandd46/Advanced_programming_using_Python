import pytest
from cal import add,div
def testaddpositivenum():
    assert add(2,3)==5
def testaddnegativenum():
    assert add(-2,-3)==-5
def testdiv():
    assert div(10,2)==5
def testdivbyzero():
    with pytest.raises(ZeroDivisionError):
        div(10,0)
#RUN :  python -m pytest main2.py -v
#run single function : python -m pytest main2.py::testdiv -v