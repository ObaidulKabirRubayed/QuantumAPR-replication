from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, BasicAer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build a 5‑qubit GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# ----- Statevector simulation (measurements must be omitted) -----
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevector = sim_result.get_statevector()
print(statevector)

# Add measurements only after the statevector has been obtained (optional)
ghz.measure(qr, cr)
ghz.draw()

