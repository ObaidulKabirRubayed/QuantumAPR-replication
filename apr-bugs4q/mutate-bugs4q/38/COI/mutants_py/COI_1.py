from qiskit import *
from qiskit.providers.aer.library import *

def main():
    q1 = QuantumCircuit(2)
    q1.save_statevector()
    q1.h(0)
    q1.save_statevector()
    q1.cx(0, 1)
    q1.save_statevector()
    job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
    statevectors = job.result().get_statevector()

if not (__name__ == '__main__'):
    unittest.main(argv=[''])