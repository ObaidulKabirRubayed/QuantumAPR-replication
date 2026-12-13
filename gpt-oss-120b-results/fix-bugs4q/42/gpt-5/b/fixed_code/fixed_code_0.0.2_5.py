from qiskit import *
from qiskit.visualization import *
from math import pi 

# Set up backend
backend = Aer.get_backend('qasm_simulator')

# Create Quantum and Classical Registers with 4 bits each
qr = QuantumRegister(4, name="qr")
cr = ClassicalRegister(4, name="cr")

# Create the quantum circuit
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")        

# Initialize counters for the result vector
n0 = 0
n1 = 0

for i in range(10):
    # Prepare the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1]) 
    qc.u1(pi, qr[0])          # deprecated, kept for compatibility
    qc.u1(pi/2, qr[1])        # deprecated, kept for compatibility
    qc.cx(qr[1], qr[2])

    # Inverse Quantum Fourier Transform
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])   # deprecated, kept for compatibility
    qc.h(qr[1])

    # R(λ⁻¹) rotation
    qc.x(qr[1])
    qc.cu3(pi/16, 0, 0, qr[0], qr[3])   # deprecated, kept for compatibility
    qc.cu3(pi/8, 0, 0, qr[1], qr[3])    # deprecated, kept for compatibility   

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cu1(pi/2, qr[0], qr[1])          # deprecated, kept for compatibility
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.u1(-pi/2, qr[1])                 # deprecated, kept for compatibility
    qc.u1(-pi, qr[0])                   # deprecated, kept for compatibility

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

    # Retrieve counts directly from the Result object (fixed)
    counts = result.get_counts(qc)
    n0 = n0 + counts.get('1000', 0)
    n1 = n1 + counts.get('1100', 0)

    # Print the raw result and a histogram
    print(result)
    plot_histogram(counts)

    # Reset the circuit for the next iteration
    qc.reset(qr)

    # Calculate and display the scale of the result vector
    if n1 != 0:
        p = n0 / n1
    else:
        p = float('inf')  # Avoid division by zero
    print(n0)
    print(n1)
    print(p)

