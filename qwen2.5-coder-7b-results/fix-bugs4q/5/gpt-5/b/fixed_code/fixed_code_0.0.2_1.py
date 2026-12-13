from qiskit import *

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit()
qc.from_qasm_str(qasm)

# Ensure the circuit is correctly set up
qc.measure(q[0], c[0])

print(qc.qasm())

