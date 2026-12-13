from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, BasicAer, execute

def main():
    """
    Create a 5‑qubit GHZ state and return its statevector.
    The measurement operation is omitted because measuring collapses the
    superposition, which leads to an incorrect statevector (all amplitude
    on |11111⟩).  The statevector simulator should be run on the pure
    quantum circuit.
    """
    # Quantum and classical registers
    qr = QuantumRegister(5, name='qr')
    cr = ClassicalRegister(5, name='cr')   # Classical register kept for compatibility

    # Build the circuit
    ghz = QuantumCircuit(qr, cr)

    # Create GHZ state: (|0…0⟩ + |1…1⟩) / √2
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])
    ghz.barrier(qr)

    # NOTE: Measurement is deliberately omitted – measuring before the
    # statevector is obtained would collapse the superposition.

    # Run on the statevector simulator
    sim_backend = BasicAer.get_backend('statevector_simulator')
    sim_result = execute(ghz, sim_backend).result()
    return sim_result.get_statevector(0)

if __name__ == "__main__":
    # When the module is executed directly, print the statevector.
    print(main())

