from qiskit import *

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# from_qasm_str is a classmethod that returns a new QuantumCircuit.
# Capture the returned circuit instead of assuming in-place modification.
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())
