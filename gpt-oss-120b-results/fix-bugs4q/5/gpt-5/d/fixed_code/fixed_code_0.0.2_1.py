from qiskit import QuantumCircuit

# Define the QASM string
qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Use the class method to create a circuit from the QASM string
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the QASM representation of the circuit
print(qc.qasm())

