from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

def main():
    # Create quantum and classical registers
    qr = QuantumRegister(5, 'qr')
    cr = ClassicalRegister(5, 'cr')
    ghz = QuantumCircuit(qr, cr)

    # Build the GHZ state
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])

    # Do NOT add measurement before the statevector simulation.
    # Measurement would collapse the quantum state and the statevector simulator
    # would then return a basis state (|11111⟩), which is the reason for the
    # incorrect result observed in the tests.

    # Simulate and obtain the statevector
    sim_backend = Aer.get_backend('statevector_simulator')
    result = execute(ghz, sim_backend).result()
    statevector = result.get_statevector()
    return statevector

if __name__ == "__main__":
    sv = main()
    print(sv)

