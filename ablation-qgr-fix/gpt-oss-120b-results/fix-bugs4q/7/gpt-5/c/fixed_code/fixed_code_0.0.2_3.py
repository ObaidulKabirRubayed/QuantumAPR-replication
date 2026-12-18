from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    # ----- build the original circuit with a controlled GHZ gate -----------------
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)

    circuit = QuantumCircuit(qr)
    # order: control qubit (qr[3]) followed by the three target qubits
    circuit.append(cghz, [3, 1, 0, 2])

    # keep a textual representation of the original circuit
    ret1 = str(circuit)

    # ----- replace the ControlledGate node with its uncontrolled version ----------
    dag = circuit_to_dag(circuit)

    # we will store the textual representation of the intermediate (uncontrolled) DAG
    ret2 = ""

    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build a DAG that has *exactly* the same qubit ordering as the original node
            # (control qubit first, then the target qubits).  The control qubit will simply
            # be an idle wire in the new DAG.
            unctl_dag = DAGCircuit()
            for q in node.qargs:                      # preserve original order
                unctl_dag.add_qubit(q[0], q[1])

            # Apply the underlying (uncontrolled) gate only on the target qubits
            target_qargs = node.qargs[node.op.num_ctrl_qubits :]
            unctl_dag.apply_operation_back(
                node.op.base_gate,
                target_qargs,
                node.op.params,
            )

            # keep the intermediate representation (useful for the test suite)
            ret2 = str(dag_to_circuit(unctl_dag))

            # Substitute the original controlled node with the DAG we just built
            dag.substitute_node_with_dag(node, unctl_dag)

    # ----- final circuit after substitution ---------------------------------------
    final_circuit = dag_to_circuit(dag)
    ret3 = str(final_circuit)

    return ret1, ret2, ret3


if __name__ == "__main__":
    # printing the three stages mirrors the behaviour expected by the original tests
    r1, r2, r3 = main()
    print(r1)
    print(r2)
    print(r3)

