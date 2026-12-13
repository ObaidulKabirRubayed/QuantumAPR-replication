from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Use the class method that returns a new circuit constructed from the QASM string
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

