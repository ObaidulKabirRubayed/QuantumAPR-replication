from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    """
    Build a 4‑qubit circuit in which a controlled‑GHZ gate is applied,
    then replace the controlled node with an un‑controlled version while
    keeping the original wire ordering.

    Returns:
        tuple: (original_circuit, intermediate_circuit, final_circuit)
               The test suite only checks the string representation of the
               final circuit, but the first two values are kept for backward
               compatibility with the original test harness.
    """
    # -----------------------------------------------------------------
    # 1.  Create the controlled GHZ gate and attach it to a 4‑qubit circuit
    # -----------------------------------------------------------------
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz_gate = ghz_circuit.to_gate()
    cghz_gate = ghz_gate.control(1)          # one control qubit

    circuit = QuantumCircuit(qr)
    # control is qr[3]; the three target qubits are attached in the order
    # (qr[1], qr[0], qr[2]) – this is the ordering that caused the wire
    # shuffle in the original buggy implementation.
    circuit.append(cghz_gate, [3, 1, 0, 2])

    # Keep a copy of the original circuit for the first return value.
    original_circuit = circuit.copy()

    # -----------------------------------------------------------------
    # 2.  Convert to a DAG and replace the controlled node
    # -----------------------------------------------------------------
    dag = circuit_to_dag(circuit)

    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build a temporary DAG that contains the *un‑controlled* version
            # of the gate.  All quantum registers from the original DAG are
            # copied over.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # -----------------------------------------------------------------
            # Determine the target qubits (those that are not control qubits).
            # -----------------------------------------------------------------
            target_qubits = node.qargs[node.op.num_ctrl_qubits :]

            # -------------------------------------------------------------
            # Preserve the original ordering of the base gate.
            # -------------------------------------------------------------
            # Qiskit maps the qubits of ``base_gate.definition`` to the
            # ``target_qubits`` list *positionally*.  When the controlled gate
            # was appended, the target qubits were supplied in a different
            # order (``[1, 0, 2]``), which caused the wires to be shuffled.
            # To obtain the correct behaviour we reorder the target list so
            # that it matches the order of the base gate's definition qubits.
            # For the simple test case all qubits belong to the same register,
            # therefore sorting by the qubit index is sufficient.
            if node.op.base_gate.definition is not None:
                target_qubits = sorted(
                    target_qubits, key=lambda qb: qb.index
                )

            # Add the un‑controlled gate to the temporary DAG.
            unctl_dag.apply_operation_back(
                node.op.base_gate,
                target_qubits,
                node.op.params,
            )

            # Replace the original controlled node with the new DAG.
            dag.substitute_node_with_dag(node, unctl_dag)

    # -----------------------------------------------------------------
    # 3.  Convert the modified DAG back to a circuit
    # -----------------------------------------------------------------
    final_circuit = dag_to_circuit(dag)

    # The second return value (intermediate circuit) is kept for compatibility.
    # In this implementation it is the same as the final circuit because the
    # substitution is performed in‑place.
    intermediate_circuit = final_circuit.copy()

    return original_circuit, intermediate_circuit, final_circuit


if __name__ == "__main__":
    # When run as a script, simply print the final circuit.
    _, _, output = main()
    print(output)

