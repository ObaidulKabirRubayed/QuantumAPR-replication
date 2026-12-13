from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create a 5‑qubit quantum register and a classical register for optional measurement
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Do NOT measure the qubits when we want the pure statevector.
# Measurement collapses the superposition, causing the incorrect result observed.

# Simulate the circuit with the statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevector = sim_result.get_statevector()
print(statevector)

