# Import necessary Qiskit components
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register and circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Replace the unsupported 'wait' gate with a Delay instruction.
# The delay duration is 1 microsecond (1e-6 seconds).
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Execute the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

