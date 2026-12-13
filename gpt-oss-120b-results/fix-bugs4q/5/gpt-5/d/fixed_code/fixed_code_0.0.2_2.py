from qiskit import QuantumCircuit

# backend = Aer.get_backend('qasm_simulator_py')  # Not needed for this example

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Use the class method `from_qasm_str` to create a circuit from the QASM string
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

