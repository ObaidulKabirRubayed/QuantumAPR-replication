from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# (Optional) visual separator – does not affect the state
ghz.barrier(qr)

# NOTE: Do NOT add measurement before obtaining the statevector.
# Measurement collapses the quantum state, giving an incorrect result.
# ghz.measure(qr, cr)   # <-- removed

# Simulate the circuit using the statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()

# Retrieve and print the statevector
statevector = sim_result.get_statevector()
print(statevector)

