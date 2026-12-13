from qiskit import (
    QuantumCircuit,
    execute,
    Aer,
)
from qiskit.visualization import plot_histogram

# Use Aer's qasm_simulator
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on the q register
circuit = QuantumCircuit(3, 3)

'''
Add a X gate on qubit 0
'''
circuit.x(0)

'''
Add a CX (CNOT) gate on control qubit 0 and target qubit 1
'''
circuit.cx(0, 1)

circuit.barrier()
# Map the quantum measurement to the classical bits in the correct order
# Qiskit returns bit-strings in big‑endian order (most‑significant bit is the
# highest‑index classical register).  To obtain the expected '110' string we
# need to map qubit 0 → classical bit 2, qubit 1 → classical bit 1, qubit 2 → classical bit 0.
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

