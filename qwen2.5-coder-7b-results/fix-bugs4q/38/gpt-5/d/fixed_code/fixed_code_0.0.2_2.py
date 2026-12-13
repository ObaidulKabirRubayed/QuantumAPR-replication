from qiskit import QuantumCircuit
from qiskit.providers.aer.library import Aer

q1 = QuantumCircuit(2)
q1.h(0)
q1.cx(0, 1)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = job.result().get_statevector()

