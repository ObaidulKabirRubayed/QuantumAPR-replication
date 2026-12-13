from qiskit import QuantumCircuit, execute, Aer
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')
q1.h(0)
q1.save_statevector(label='after_hadamard')
q1.cx(0, 1)
q1.save_statevector(label='final')
simulator = AerSimulator()
job = execute(q1, simulator, shots=1024)
result = job.result()
statevectors = result.data(0)['saved_state']

