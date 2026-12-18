from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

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
ghz.barrier(qr)

# No measurement here – we want the pure statevector of the GHZ state.
# (Measurements collapse the quantum state, which is why the original code
# returned an incorrect result.)

# Choose a statevector simulator backend
sim_backend = Aer.get_backend('statevector_simulator')

# Execute the circuit and obtain the statevector
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

