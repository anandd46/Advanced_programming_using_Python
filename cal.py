import pytest

@pytest.mark.slow
def add(a,b):
    return a+b

@pytest.mark.smoke
def div(a,b):
    if b==0:
        raise ZeroDivisionError("cannot divide")
    return a/b