from qiskit import *
#backend = Aer.get_backend('qasm_simulator_py')

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

qc = QuantumCircuit(1)  # Initialize with the correct number of qubits
qc.from_qasm_str(qasm)

print( qc.qasm() )

