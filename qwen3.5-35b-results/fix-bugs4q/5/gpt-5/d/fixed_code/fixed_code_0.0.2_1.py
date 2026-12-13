from qiskit import *
#backend = Aer.get_backend('qasm_simulator_py')

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit.from_qasm_string(qasm)

print( qc.qasm() )

