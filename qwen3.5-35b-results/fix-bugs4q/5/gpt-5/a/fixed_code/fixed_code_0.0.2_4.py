from qiskit import QuantumCircuit
from qiskit.qasm2 import loads

#backend = Aer.get_backend('qasm_simulator_py')

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = loads(qasm)

print( qc.qasm() )

