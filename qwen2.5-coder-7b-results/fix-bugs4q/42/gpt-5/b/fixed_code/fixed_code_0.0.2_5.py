from qiskit import *
from qiskit.visualization import *
from math import pi 

backend = Aer.get_backend('qasm_simulator')

# Create Quantum Register called "qr" with 4 qubits
qr = QuantumRegister(4, name="qr")

# Create Quantum Register called "cr" with 4 qubits
cr = ClassicalRegister(4, name="cr")

# Creating Quantum Circuit called "qc" involving your Quantum Register "qr"
# and your Classical Register "cr"
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

# Initialize times that we get the result vector 
n0 = 0
n1 = 0

for i in range(10):
    # Set the input|b> state
    qc.x(qr[2])

    # Set the phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1]) 
    qc.p(pi, qr[0])  # Replace u1(pi) with p(pi)
    qc.p(pi/2, qr[1])  # Replace u1(pi/2) with p(pi/2)
    qc.cx(qr[1], qr[2])

    # The quantum inverse Fourier transform 
    qc.h(qr[0])
    qc.cp(-pi/2, qr[0], qr[1])  # Replace cu1(-pi/2) with cp(-pi/2)
    qc.h(qr[1])

    # R（lamda^-1） Rotation
    qc.x(qr[1])
    qc.cp(pi/16, 0, 0, qr[0], qr[3])  # Replace cu3(pi/16, 0, 0) with cp(pi/16, 0, 0)
    qc.cp(pi/8, 0, 0, qr[1], qr[3])  # Replace cu3(pi/8, 0, 0) with cp(pi/8, 0, 0)   

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi/2, qr[0], qr[1])  # Replace cu1(pi/2) with cp(pi/2)
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi/2, qr[1])  # Replace u1(-pi/2) with p(-pi/2)
    qc.p(-pi, qr[0])  # Replace u1(-pi) with p(-pi)

    qc.h(qr[1]) 
    qc.h(qr[0])

    # To measure the whole quantum register
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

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

    # Calculate the scale of the elements in result vector and print it
    p = n0 / n1 if n1 != 0 else 0
    print(n0)
    print(n1)
    print(p)

