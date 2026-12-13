from qiskit import (
    QuantumCircuit,
    execute,
    Aer,
)
from qiskit.visualization import plot_histogram

# Use Aer's qasm_simulator
simulator = Aer.get_backend("qasm_simulator")

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

# Add an X gate on qubit 0
circuit.x(0)

# Add a CX (CNOT) gate on control qubit 0 and target qubit 1
circuit.cx(0, 1)

circuit.barrier()

# Map the quantum measurement to the classical bits.
# The classical bits are ordered from most‑significant (left) to least‑significant (right)
# in the output string, so we map qubit 0 → classical bit 2, qubit 1 → classical bit 1,
# and qubit 2 → classical bit 0 to obtain the expected '110' result.
circuit.measure([0, 1, 2], [2, 1, 0])

# Execute the circuit on the qasm simulator
job = execute(circuit, simulator, shots=1000)

# Grab results from the job
result = job.result()

# Returns counts
counts = result.get_counts(circuit)
print("\nTotal count:", counts)

# Draw the circuit
circuit.draw()

