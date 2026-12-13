from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, BasicAer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Prepare the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Optional visual separator; does not affect the statevector
ghz.barrier(qr)

# Do NOT add measurement operations before the statevector simulation.
# Measurement collapses the state, which is why the original code returned |11111⟩ only.
# The statevector simulator should receive the circuit *without* measurements.

# Simulate and obtain the statevector
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

