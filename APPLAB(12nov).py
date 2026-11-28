# def iseven(n):
#     return n % 2 == 0

# testnum = [4, 7, 0, -8, -5, "2"]

# for n in testnum:
#     if type(n) == str:
#         assert n == "2"
#         print("string")
#         continue

#     res = iseven(n)

#     if res:
#         print(f"{n} is even")
#     else:
#         print(f"{n} is odd")
        
        
        
        
def add(a, b):
    return a + b

def divide(a, b):
    return a / b



import unittest
from calc import add, divide

class TestCalc(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-2, 2), 0)
        self.assertEqual(add(0, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(20, 4), 5)
        self.assertEqual(divide(5, 2), 2.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)