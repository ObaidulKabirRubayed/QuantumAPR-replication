from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# from_qasm_str is a class method that returns a new QuantumCircuit
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

