from qiskit import Aer, QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.visualization import plot_histogram
from math import pi

# backend for simulation
backend = Aer.get_backend('qasm_simulator')

# create quantum and classical registers
qr = QuantumRegister(4, name="qr")
cr = ClassicalRegister(4, name="cr")

# create quantum circuit
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

# counters for the result vector
n0 = 0
n1 = 0

for i in range(10):
    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi / 2, qr[1])
    qc.cx(qr[1], qr[2])

    # Quantum inverse Fourier transform
    qc.h(qr[0])
    qc.cu1(-pi / 2, qr[0], qr[1])
    qc.h(qr[1])

    # R(λ^-1) rotation
    qc.x(qr[1])
    qc.cu3(pi / 16, 0, 0, qr[0], qr[3])
    qc.cu3(pi / 8, 0, 0, qr[1], qr[3])

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cu1(pi / 2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.u1(-pi / 2, qr[1])
    qc.u1(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

    # Execute the circuit
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Extract counts and update totals
    counts = result.get_counts(qc)          # corrected access
    n0 += counts.get('1000', 0)             # safely handle missing keys
    n1 += counts.get('1100', 0)

    # Display result and histogram
    print(result)
    plot_histogram(counts)

    # Reset the circuit for the next iteration
    qc.reset(qr)

    # Compute and print the ratio
    p = n0 / n1 if n1 != 0 else float('inf')
    print("n0 =", n0)
    print("n1 =", n1)
    print("p  =", p)

