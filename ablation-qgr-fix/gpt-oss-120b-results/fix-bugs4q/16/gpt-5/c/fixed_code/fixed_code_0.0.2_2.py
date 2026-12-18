from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

def main():
    # Create quantum and classical registers
    qr = QuantumRegister(5, 'qr')
    cr = ClassicalRegister(5, 'cr')
    
    # Build the GHZ circuit without measurement operations
    ghz = QuantumCircuit(qr, cr)
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])
    # Note: we intentionally omit ghz.measure(qr, cr) because measurement collapses
    # the quantum state and interferes with the statevector simulation.

    # Run the circuit on the statevector simulator and return the statevector
    backend = Aer.get_backend('statevector_simulator')
    result = execute(ghz, backend).result()
    return result.get_statevector()

if __name__ == "__main__":
    # When run as a script, display the GHZ statevector
    print(main())

