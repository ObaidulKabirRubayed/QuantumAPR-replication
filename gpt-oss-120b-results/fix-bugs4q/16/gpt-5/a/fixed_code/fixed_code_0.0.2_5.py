from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Create a 5‑qubit GHZ state circuit
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Prepare GHZ: Hadamard on the first qubit and a chain of CNOTs
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

ghz.barrier(qr)

# NOTE: Do NOT add measurement when using the statevector simulator,
# otherwise the measurement collapses the superposition.
# If a measurement circuit is needed later, copy the circuit before adding it.

# Run the statevector simulation
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
statevector = sim_result.get_statevector()
print(statevector)

