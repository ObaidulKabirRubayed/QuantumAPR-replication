from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

def main():
    """
    Returns the statevector of a 5‑qubit GHZ state.
    The measurement operations are omitted because they collapse the
    quantum state when using the statevector simulator.
    """
    # Quantum and classical registers
    qr = QuantumRegister(5, "qr")
    cr = ClassicalRegister(5, "cr")
    ghz = QuantumCircuit(qr, cr)

    # Create GHZ state
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])
    # No measurement – we want the pure statevector

    # Simulate with the statevector simulator
    backend = Aer.get_backend("statevector_simulator")
    result = execute(ghz, backend).result()
    return result.get_statevector()

if __name__ == "__main__":
    sv = main()
    print(sv)

