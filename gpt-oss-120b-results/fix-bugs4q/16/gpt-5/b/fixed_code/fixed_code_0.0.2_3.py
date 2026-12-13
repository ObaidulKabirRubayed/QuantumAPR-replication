from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, BasicAer, execute

# Create a 5‑qubit quantum register and a corresponding classical register
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# NOTE: Do **not** measure the qubits when using the statevector simulator.
# Measuring collapses the superposition and yields only one basis state.
# ghz.measure(qr, cr)

# Simulate the circuit and obtain the statevector
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

