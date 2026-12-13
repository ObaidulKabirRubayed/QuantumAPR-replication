from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Create a 5‑qubit register and a corresponding classical register
qr = QuantumRegister(5, "qr")
cr = ClassicalRegister(5, "cr")
ghz = QuantumCircuit(qr, cr)

# Build a GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# NOTE: Do **not** measure the qubits when using the statevector simulator.
# Measurement collapses the superposition, resulting in a computational‑basis
# state instead of the intended GHZ superposition.
# ghz.measure(qr, cr)

# Run the circuit on the statevector simulator
sim_backend = Aer.get_backend("statevector_simulator")
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

