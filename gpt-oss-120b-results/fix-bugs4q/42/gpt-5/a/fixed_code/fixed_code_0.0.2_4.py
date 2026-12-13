from qiskit import *
from qiskit.visualization import *
from math import pi 

# get the Aer simulator backend
backend = Aer.get_backend('qasm_simulator')

# create Quantum Register called "qr" with 4 qubits
qr = QuantumRegister(4, name="qr")
# create Classical Register called "cr" with 4 bits
cr = ClassicalRegister(4, name="cr")

# create Quantum Circuit called "qc" involving your Quantum Register "qr"
# and your Classical Register "cr"
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

# initialize counters for the result vector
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

    # R(λ⁻¹) rotation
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

    # Measure the whole quantum register
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

    # Execute the circuit
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Retrieve the counts dictionary
    counts = result.get_counts(qc)

    # Update the counters (use .get to avoid KeyError if a count is missing)
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print the raw result and plot the histogram
    print(result)
    plot_histogram(counts)

    # Reset the circuit for the next iteration
    qc.reset(qr)

    # Calculate the scale of the elements in the result vector and print it.
    if n1 != 0:
        p = n0 / n1
    else:
        p = float('inf')  # avoid division by zero
    print(n0)
    print(n1)
    print(p)

