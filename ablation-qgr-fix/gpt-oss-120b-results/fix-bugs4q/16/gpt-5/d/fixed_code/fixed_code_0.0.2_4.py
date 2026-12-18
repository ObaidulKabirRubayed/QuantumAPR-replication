from qiskit import QuantumCircuit, QuantumRegister, Aer, execute


def main():
    # Create a quantum register with 5 qubits
    qr = QuantumRegister(5, 'qr')
    # Initialize the circuit without classical registers because we only need the statevector
    ghz = QuantumCircuit(qr)

    # Create GHZ state: H on the first qubit and a chain of CNOTs
    ghz.h(qr[0])
    ghz.cx(qr[0], qr[1])
    ghz.cx(qr[1], qr[2])
    ghz.cx(qr[2], qr[3])
    ghz.cx(qr[3], qr[4])

    # Simulate the circuit with the statevector simulator
    sim_backend = Aer.get_backend('statevector_simulator')
    sim_result = execute(ghz, sim_backend).result()
    statevector = sim_result.get_statevector(ghz)

    return statevector


if __name__ == "__main__":
    # Print the resulting statevector when the script is run directly
    print(main())

