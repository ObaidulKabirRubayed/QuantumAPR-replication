from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create a 5‑qubit register and (optionally) a classical register for later measurements
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# Do NOT measure before obtaining the statevector; measurement would collapse the superposition.
# ghz.measure(qr, cr)   # <-- removed for statevector simulation

# Visualise the circuit (optional)
ghz.draw()

# Run the statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

