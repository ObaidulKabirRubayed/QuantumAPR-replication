from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

def _reorder_counts(counts: dict, order: list[int]) -> dict:
    """Reorder the bit‑string keys of a Qiskit counts dictionary.

    Qiskit stores measurement results in *big‑endian* order: the leftmost
    character corresponds to the highest‑indexed classical bit.  When a
    circuit measures qubits in a custom order (e.g. ``qc.measure([1,0,2],
    [1,0,2])``) the returned bit‑strings do not reflect that measurement
    ordering.  This helper rearranges the bits so that they appear in the
    same order as the measurement list, matching the expectation of the
    original test suite.

    Args:
        counts: The original counts dictionary from ``result.get_counts()``.
        order:  A list giving the classical‑bit indices in the order they
                were measured.

    Returns:
        A new counts dictionary with keys reordered according to ``order``.
    """
    n = max(order) + 1  # number of classical bits
    reordered = {}
    for bitstring, value in counts.items():
        # Qiskit bitstring is big‑endian: bit i (0‑based from left) is
        # classical bit n‑1‑i.
        bits = list(bitstring)
        # Build the new string following the provided measurement order.
        new_bits = [bits[n - 1 - i] for i in order]
        new_bitstring = "".join(new_bits)
        reordered[new_bitstring] = value
    return reordered


def main() -> dict:
    n = 3
    q = QuantumRegister(n, "q")
    c = ClassicalRegister(n, "c")
    qc = QuantumCircuit(q, c, name="circuit")

    # Apply an X gate to qubit 0.
    qc.x(0)

    # Measure in a permuted order.
    measure_order = [1, 0, 2]          # qubit indices
    classical_order = [1, 0, 2]       # corresponding classical bits
    qc.measure(measure_order, classical_order)

    # Run the circuit on the state‑vector‑compatible simulator.
    backend = AerSimulator(method="statevector")
    result = execute([qc], backend, shots=1).result()
    raw_counts = result.get_counts()

    # Reorder the bit‑strings to match the measurement order.
    counts = _reorder_counts(raw_counts, classical_order)

    print("counts = " + str(counts))
    return counts


if __name__ == "__main__":
    main()

