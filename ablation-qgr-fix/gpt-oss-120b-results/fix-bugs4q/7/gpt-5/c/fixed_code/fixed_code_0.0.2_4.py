from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    """
    Build a circuit containing a 1‑control GHZ gate, then replace the
    controlled node with an uncontrolled version while keeping the original
    wire ordering.
    Returns the string representations of:
      1. the original circuit,
      2. the temporary uncontrolled DAG that is substituted,
      3. the final circuit after substitution.
    """
    # -----------------------------------------------------------------
    # 1. Build the original circuit with a controlled GHZ gate
    # -----------------------------------------------------------------
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)                     # 1‑control GHZ

    circuit = QuantumCircuit(qr)
    # order: control qubit followed by the three target qubits
    circuit.append(cghz, [qr[3], qr[1], qr[0], qr[2]])

    orig_str = str(circuit)

    # -----------------------------------------------------------------
    # 2. Replace the controlled node with its uncontrolled version
    # -----------------------------------------------------------------
    dag = circuit_to_dag(circuit)

    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Create a DAG that holds the uncontrolled (base) gate.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Apply the base gate only on the target qubits.
            target_qubits = node.qargs[node.op.num_ctrl_qubits :]
            unctl_dag.apply_operation_back(
                node.op.base_gate, target_qubits, node.op.params
            )

            unctl_str = str(dag_to_circuit(unctl_dag))

            # Substitute the controlled node with the new DAG.
            # ``wires=node.qargs`` guarantees that the original wire
            # ordering is preserved (control qubit becomes idle).
            dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)
            break  # only one controlled node in this example

    final_str = str(dag_to_circuit(dag))
    return orig_str, unctl_str, final_str


if __name__ == "__main__":
    # printing the three stages for manual inspection
    r1, r2, r3 = main()
    print(r1)
    print(r2)
    print(r3)

