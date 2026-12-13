from qiskit import *

# Create a 5‑qubit quantum register and a corresponding classical register
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state: (|00000⟩ + |11111⟩) / √2
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# NOTE: Do NOT measure before running the statevector simulator.
# Measuring would collapse the superposition to a basis state,
# which is why the original code returned only the |11111⟩ component.
# The measurement can be added later if a circuit for execution on a real device is needed.

# Get the statevector of the GHZ circuit
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

