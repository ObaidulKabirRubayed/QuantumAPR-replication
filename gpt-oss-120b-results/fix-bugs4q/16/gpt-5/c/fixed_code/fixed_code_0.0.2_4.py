from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create a 5-qubit quantum register and a 5-bit classical register
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Prepare the GHZ state: apply a Hadamard to the first qubit and chain CNOTs
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Optional visual separator (does not affect the state)
ghz.barrier(qr)

# NOTE: Do NOT add measurement before retrieving the statevector.
# Measurement collapses the quantum state, which is why the original code
# returned only the |111…⟩ component. We obtain the statevector directly.

# Simulate the circuit using the statevector simulator
sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector(0))

