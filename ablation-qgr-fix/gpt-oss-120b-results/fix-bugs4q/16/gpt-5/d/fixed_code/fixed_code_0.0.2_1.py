from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Create the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# The statevector simulator works on the pure quantum state,
# so we must not include measurement operations before the simulation.
# (Measurements are non‑unitary and would collapse the superposition.)
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevector = sim_result.get_statevector()  # no index needed for a single circuit
print(statevector)

