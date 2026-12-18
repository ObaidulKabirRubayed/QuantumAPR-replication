from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Optional visual separator; does not affect the state
ghz.barrier()

# ----- Do NOT measure before getting the statevector -----
# Measurement collapses the quantum state, so it must be omitted when the
# intention is to retrieve the pure GHZ statevector.

# Run the circuit on the statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, backend=sim_backend).result()
statevector = sim_result.get_statevector()
print(statevector)

