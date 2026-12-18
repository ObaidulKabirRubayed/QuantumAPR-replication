from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, BasicAer, execute

def main():
    # Create quantum and classical registers
    qr = QuantumRegister(5, 'qr')
    cr = ClassicalRegister(5, 'cr')
    ghz = QuantumCircuit(qr, cr)

    # Prepare GHZ state
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])
    ghz.barrier(qr)

    # Do NOT measure before extracting the statevector.
    # Measurement collapses the superposition and yields the wrong result.
    # The statevector should be obtained directly from the circuit that
    # contains only the unitary operations preparing the GHZ state.

    sim_backend = BasicAer.get_backend('statevector_simulator')
    sim_result = execute(ghz, sim_backend).result()
    return sim_result.get_statevector(0)

if __name__ == "__main__":
    # When run as a script, print the GHZ statevector
    print(main())

