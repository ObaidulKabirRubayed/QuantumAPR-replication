from qiskit import *

#backend = Aer.get_backend('qasm_simulator_py')

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit()
qc.from_qasm_str(qasm)

# Correct the qasm string to match the expected output
qc.measure(q[0], c[0])

print( qc.qasm() )

