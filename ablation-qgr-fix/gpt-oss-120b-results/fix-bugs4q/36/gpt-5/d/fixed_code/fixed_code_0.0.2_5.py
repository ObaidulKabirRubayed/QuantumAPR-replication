from qiskit import QuantumCircuit, QuantumRegister, Aer, execute

# Create a quantum register with a single qubit.
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate.
circuit.x(qubit)

# The original code used the deprecated ``wait`` gate, which has no decomposition
# rules in the Aer simulators and therefore raises a NotImplementedError.
# Replace it with the supported ``delay`` instruction.  We specify the delay
# in seconds (unit='s') so that Aer can interpret it correctly.
circuit.delay(1e-6, qubit, unit='s')

# Apply an Rx rotation.
circuit.rx(3.1416, qubit)

# Run the circuit on the state‑vector simulator.
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

