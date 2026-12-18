from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

def main():
    n = 3
    q = QuantumRegister(n, "q")
    c = ClassicalRegister(n, "c")
    qc = QuantumCircuit(q, c, name="circuit")
    qc.x(0)  # put qubit 0 in state |1>

    # Measure qubits in the natural order but permute the classical bits
    # so that the result of qubit 0 is stored in classical bit 1.
    qc.measure([0, 1, 2], [1, 0, 2])

    backend = QasmSimulator()
    backend_options = {"method": "statevector"}
    result = execute([qc], backend, backend_options=backend_options, shots=1).result()
    return result.get_counts()


if __name__ == "__main__":
    print("counts =", main())

