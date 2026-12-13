from qiskit import (
    QuantumCircuit,
    execute,
    Aer,
)
from qiskit.visualization import plot_histogram

# Use Aer's qasm_simulator
simulator = Aer.get_backend('qasm_simulator')

# Create a Quantum Circuit acting on 3 qubits and 3 classical bits
circuit = QuantumCircuit(3, 3)

# Add a X gate on qubit 0
circuit.x(0)

# Add a CX (CNOT) gate with control qubit 0 and target qubit 1
circuit.cx(0, 1)

circuit.barrier()

# Map the quantum measurement to the classical bits.
# Qiskit reports measurement results in little‑endian order (the first
# classical bit is the least‑significant bit). To obtain the expected
# bitstring '110' we need to reverse the mapping: qubit 0 → c2,
# qubit 1 → c1, qubit 2 → c0.
circuit.measure([0, 1, 2], [2, 1, 0])

# Execute the circuit on the qasm simulator
job = execute(circuit, simulator, shots=1000)

# Grab results from the job
result = job.result()

# Returns counts
counts = result.get_counts(circuit)
print("\nTotal count:", counts)

# Draw the circuit (optional)
circuit.draw()

