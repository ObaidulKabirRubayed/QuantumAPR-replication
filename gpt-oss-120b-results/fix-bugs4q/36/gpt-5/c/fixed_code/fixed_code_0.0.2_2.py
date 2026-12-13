#from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
#from qiskit.extensions.standard import RXGate, RYGate, RZGate, U3Gate
#from qiskit.extensions.simulator import wait
from qiskit.extensions.simulator import *
from qiskit import *

from qiskit import execute, BasicAer, Aer

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit)
# Use a delay (wait) operation that is supported by the current Qiskit version
circuit.delay(1e-6, qubit, unit='s')
circuit.rx(3.1416, qubit)

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

