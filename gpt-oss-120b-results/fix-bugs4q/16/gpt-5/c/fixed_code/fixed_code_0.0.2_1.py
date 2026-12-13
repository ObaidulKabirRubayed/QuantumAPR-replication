from qiskit import *

# Create a 5‑qubit register and a corresponding classical register
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state: put qubit 0 into superposition and entangle the rest with CNOTs
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Optional barrier for readability (does not affect the state)
ghz.barrier(qr)

# -------------------------------------------------------------------------
# NOTE: Measuring the qubits *before* obtaining the statevector collapses the
# superposition and yields a deterministic basis state (|11111⟩ in this case).
# To obtain the correct GHZ statevector we must **not** include the measurement
# operation in the circuit that is executed on the statevector simulator.
# -------------------------------------------------------------------------

# ghz.measure(qr, cr)   # <-- removed to preserve the GHZ superposition

# Visualise the circuit (optional)
ghz.draw()

# Run the circuit on the statevector simulator
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()

# Print the resulting statevector
print(sim_result.get_statevector())

