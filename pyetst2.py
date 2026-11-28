import pytest
def iseven(n):
    return n%2==0
@pytest.mark.parametrize("n,expected",[(2,True),(7,False),(0,True),(-4,True),(-3,False)])
def testiseven(n,expected):
    assert iseven(n)==expected