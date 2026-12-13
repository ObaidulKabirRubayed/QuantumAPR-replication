from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create a 5‑qubit GHZ circuit
qr = QuantumRegister(5, "qr")
cr = ClassicalRegister(5, "cr")
ghz = QuantumCircuit(qr, cr)

# Prepare the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# No measurement here – measuring would collapse the superposition,
# and the statevector obtained afterwards would be the post‑measurement state.
# The measurement can be added later if a classical result is needed.

# Simulate with the statevector simulator
sim_backend = Aer.get_backend("statevector_simulator")
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

