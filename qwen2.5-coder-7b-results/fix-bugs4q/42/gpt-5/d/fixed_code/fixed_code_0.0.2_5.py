from qiskit import *
from qiskit.visualization import *
from math import pi 

backend = Aer.get_backend('qasm_simulator')

# Create Quantum Registers
qr = QuantumRegister(4, name="qr")
cr = ClassicalRegister(4, name="cr")

# Create Quantum Circuit
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")        

# Initialize variables to store results
n0 = 0
n1 = 0

for i in range(10):
    # Set the input|b> state
    qc.x(qr[2])

    # Set the phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1]) 
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Quantum inverse Fourier transform
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lamda^-1) Rotation
    qc.x(qr[1])
    qc.cu3(pi/16, 0, 0, qr[0], qr[3])
    qc.cu3(pi/8, 0, 0, qr[1], qr[3])   

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cu1(pi/2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.u1(-pi/2, qr[1])
    qc.u1(-pi, qr[0])

    qc.h(qr[1]) 
    qc.h(qr[0])

    # Measure the whole quantum register
    qc.measure(qr, cr)

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Get the sum of all results
    n0 += result.get_counts(qc).get('1000', 0)
    n1 += result.get_counts(qc).get('1100', 0)

    # Print the result
    print(result)
    plot_histogram(result.get_counts())

    # Reset the circuit
    qc.reset(qr)

    # Calculate the scale of the elements in the result vector and print it
    p = n0 / n1
    print(n0)
    print(n1)
    print(p)

