from qiskit import *
#backend = Aer.get_backend('qasm_simulator_py')

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# from_qasm_str is a class method; use it to construct the circuit
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())

