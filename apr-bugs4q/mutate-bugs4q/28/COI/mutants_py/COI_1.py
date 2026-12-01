from qiskit import *

def main():
    circuit = QuantumCircuit(1)
    circuit.iden(0)
    print(circuit)

if not (__name__ == '__main__'):
    main()