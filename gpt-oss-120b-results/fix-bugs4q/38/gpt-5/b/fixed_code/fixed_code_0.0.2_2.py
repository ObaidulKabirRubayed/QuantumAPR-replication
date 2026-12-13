from qiskit import QuantumCircuit, Aer, execute

# Create a 2-qubit quantum circuit
q1 = QuantumCircuit(2)

# Save the initial statevector with a unique label
q1.save_statevector(label="statevector_initial")

# Apply a Hadamard gate on qubit 0 and save the new statevector
q1.h(0)
q1.save_statevector(label="statevector_after_h")

# Apply a CNOT gate and save the final statevector
q1.cx(0, 1)
q1.save_statevector(label="statevector_final")

# Run the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(q1, backend=backend, shots=1024)

# Retrieve the saved statevectors using their labels
result = job.result()
initial_state = result.get_statevector("statevector_initial")
state_after_h = result.get_statevector("statevector_after_h")
final_state = result.get_statevector("statevector_final")

# Example: print the final statevector
print("Final statevector:", final_state)

