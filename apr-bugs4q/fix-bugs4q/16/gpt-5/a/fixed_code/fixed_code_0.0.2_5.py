from qiskit import Aer, QuantumCircuit, execute
import numpy as np

# Build a 5-qubit GHZ circuit without measurements
ghz = QuantumCircuit(5)
ghz.h(0)
ghz.cx(0, 1)
ghz.cx(1, 2)
ghz.cx(2, 3)
ghz.cx(3, 4)

# Simulate and print the statevector
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()
print(np.array(result.get_statevector(ghz)))

