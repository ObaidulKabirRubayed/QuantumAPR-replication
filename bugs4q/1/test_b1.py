import unittest
from buggy_1 import main


class Test(unittest.TestCase):

    def test_b1(self):
        with self.assertRaises(Exception):
            main()
        # try:
        #     # from qiskit import QuantumCircuit
        #     # qc = QuantumCircuit(3)
        #     # qc.cx(0, 1, label='Label', ctrl_state=0)
        #     # qc.ccx(0, 1, 2, label='Label', ctrl_state=1)
        #     main()
        # except TypeError as e:
        #     self.assertEqual(type(e), TypeError)
        # else:
        #     self.fail('TypeError not raised')
        # with self.assertRaises(Exception):
        #     main()
        # self.assertRaises(Exception, main)
    # def test_b2(self):
    #     try:
    #         # from qiskit import QuantumCircuit
    #         # qc = QuantumCircuit(3)
    #         # qc.cx(0, 1, label='Label', ctrl_state=0)
    #         # qc.ccx(0, 1, 2, label='Label', ctrl_state=1)
    #         main()
    #     except TypeError as e:
    #         self.assertEqual(type(e), TypeError)
    #     else:
    #         self.fail('TypeError not raised')
    #     with self.assertRaises(Exception):
    #         main()


if __name__ == '__main__':
    unittest.main(argv=[''])
