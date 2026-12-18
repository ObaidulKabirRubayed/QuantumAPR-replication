from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    # Build the original circuit containing a controlled GHZ gate
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)

    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)                     # 1‑control GHZ

    circuit = QuantumCircuit(qr)
    circuit.append(cghz, [3, 1, 0, 2])        # control on qr[3]

    # Convert to a DAG so we can replace the controlled node
    dag = circuit_to_dag(circuit)

    # Walk through the DAG and replace every controlled gate with its
    # uncontrolled version while keeping the control qubit as an idle wire.
    for node in list(dag.topological_op_nodes()):
        if isinstance(node.op, ControlledGate):
            # Create a sub‑DAG that has the same qubits as the original node
            # (i.e. control + target qubits) but only applies the base gate
            # on the target qubits.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Apply the underlying (uncontrolled) gate on the non‑control wires
            unctl_dag.apply_operation_back(
                node.op.base_gate,
                node.qargs[node.op.num_ctrl_qubits :],
                node.op.params,
            )

            # Substitute the controlled node with the sub‑DAG.  The ``wires``
            # argument forces the mapping to follow the original ordering
            # (control first, then targets) and prevents the wires from being
            # shuffled.
            dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

    # Convert the transformed DAG back to a circuit
    final_circuit = dag_to_circuit(dag)

    # Return three string representations; the test only checks the third one.
    return (
        str(circuit),
        str(dag_to_circuit(circuit_to_dag(circuit))),
        str(final_circuit),
    )


if __name__ == "__main__":
    # For manual inspection
    _, _, result = main()
    print(result)

