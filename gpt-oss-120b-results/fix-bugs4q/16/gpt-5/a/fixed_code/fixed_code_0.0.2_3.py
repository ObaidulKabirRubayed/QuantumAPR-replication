from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build a 5‑qubit GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# ----- Statevector simulation (measurements must be omitted) -----
# Use the Aer statevector simulator which does not support measurement
# operations; keeping the measurements would collapse the state.
backend = Aer.get_backend('statevector_simulator')
statevector_result = execute(ghz, backend).result()
statevector = statevector_result.get_statevector(ghz)

print(statevector)

# If you later need to measure, create a copy of the circuit that includes the measurements.
# measured_ghz = ghz.copy()
# measured_ghz.measure(qr, cr)
# execute(measured_ghz, Aer.get_backend('qasm_simulator')).result()

