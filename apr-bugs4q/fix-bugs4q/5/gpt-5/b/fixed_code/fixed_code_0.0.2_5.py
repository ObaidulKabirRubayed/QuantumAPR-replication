from qiskit import *

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# from_qasm_str returns a new QuantumCircuit; assign it instead of calling on an empty instance
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

