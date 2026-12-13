from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

sim = AerSimulator()
q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')
q1.h(0)
q1.save_statevector(label='after_hadamard')
q1.cx(0, 1)
q1.save_statevector(label='final')
job = sim.run(q1)
statevectors = job.result()

