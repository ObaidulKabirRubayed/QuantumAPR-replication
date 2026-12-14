from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit(1, 1)  # Initialize the QuantumCircuit with the correct number of qubits and classical bits
qc.from_qasm_str(qasm)

print( qc.qasm() )

