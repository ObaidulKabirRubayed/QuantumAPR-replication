from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, name='qr')
cr = ClassicalRegister(5, name='cr')

# Build GHZ state circuit
ghz = QuantumCircuit(qr, cr)

# Apply Hadamard to the first qubit and chain CNOTs to create the GHZ superposition
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# OPTIONAL: measurement can be added after obtaining the statevector if needed
# ghz.barrier()
# ghz.measure(qr, cr)

# Run the circuit on the statevector simulator (no measurement before simulation)
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevector = sim_result.get_statevector()
print(statevector)

