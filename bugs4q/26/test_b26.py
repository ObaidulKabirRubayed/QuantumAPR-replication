import unittest
from qiskit.test import QiskitTestCase
from buggy_26 import main


class Test(QiskitTestCase,unittest.TestCase):
    def test_b26(self):
        counts = main()
        self.assertDictAlmostEqual({'00':250 ,'01': 250,'10': 250,'11': 250}, counts, delta=500)

if __name__ == '__main__':
    unittest.main(argv=[''])
