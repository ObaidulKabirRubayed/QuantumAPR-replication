from qiskit import QuantumCircuit
from qiskit.providers.aer import Aer
from qiskit.execute import execute

q1 = QuantumCircuit(2)
q1.save_statevector()  # Save initial state
q1.h(0)
q1.save_statevector()  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector()  # Save state after CNOT (also a final state)

# Execute the circuit and retrieve the statevector
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = job.result().get_statevector(q1)

