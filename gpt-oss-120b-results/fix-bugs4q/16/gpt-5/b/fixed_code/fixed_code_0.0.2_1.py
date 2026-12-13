from qiskit import *

# Create quantum and classical registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
# Build the GHZ circuit
ghz = QuantumCircuit(qr, cr)

# Create the GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# NOTE: Do NOT add measurement when using the statevector simulator,
# because measurements collapse the state. If a measurement is needed
# for other backends, it can be added after the statevector is obtained.
# ghz.measure(qr, cr)   # <-- removed for correct statevector output

# Visualize the circuit (optional)
# ghz.draw()

# Run on the statevector simulator
sim_backend = BasicAer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())

