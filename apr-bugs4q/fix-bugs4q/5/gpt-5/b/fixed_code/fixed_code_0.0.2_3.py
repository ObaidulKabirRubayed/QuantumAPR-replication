from qiskit import *

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Use the class method that returns a new QuantumCircuit instance
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

