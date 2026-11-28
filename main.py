
import unittest
from cal import add, div

class TestAdd(unittest.TestCase):
    def test_add_true(self):
        self.assertEqual(add(5, 7), 12)
    def test_add_false(self):
        self.assertEqual(add(7, 8), 15)
    def test_add_type_error(self):
        with self.assertRaises(TypeError):
            add("5", 7)

class TestDivision(unittest.TestCase):

    def test_div(self):
        self.assertEqual(div(12, 3), 4)
    def test_div_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            div(12, 0)


def create_test_suite():
    suite = unittest.TestSuite()
    suite.addTest(TestAdd("test_add_true"))
    suite.addTest(TestAdd("test_add_false"))
    suite.addTest(TestAdd("test_add_type_error"))
    suite.addTest(TestDivision("test_div"))
    suite.addTest(TestDivision("test_div_by_zero"))
    return suite
if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(create_test_suite())


#RUN : python -m unittest main.py -v  
#python -m unittest main.TestAdd -v