from qiskit import QuantumCircuit, QuantumRegister, Aer, execute

def main():
    # Create a 5‑qubit quantum register and a circuit without measurement.
    qr = QuantumRegister(5, 'qr')
    ghz = QuantumCircuit(qr)

    # Build the GHZ state.
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])

    # Run on the statevector simulator (no measurement, so the superposition is preserved).
    backend = Aer.get_backend('statevector_simulator')
    result = execute(ghz, backend).result()
    return result.get_statevector()

if __name__ == "__main__":
    # Print the statevector when the script is executed directly.
    print(main())

