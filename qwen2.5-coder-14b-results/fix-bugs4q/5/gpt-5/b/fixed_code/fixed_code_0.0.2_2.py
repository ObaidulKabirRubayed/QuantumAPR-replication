from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit(1, 1)  # Initialize with 1 qubit and 1 classical bit
qc.from_qasm_str(qasm)

print( qc.qasm() )

