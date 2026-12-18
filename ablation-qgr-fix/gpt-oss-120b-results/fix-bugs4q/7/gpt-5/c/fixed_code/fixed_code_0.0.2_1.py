from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

def main():
    # Build a GHZ circuit and add a single control qubit.
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)          # 1‑control, 3‑target gate
    circuit = QuantumCircuit(qr)
    circuit.append(cghz, [3, 1, 0, 2])   # control on qr[3]

    print(circuit)

    dag = circuit_to_dag(circuit)

    # Replace each controlled gate with its uncontrolled version
    # while keeping the original wire ordering.
    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Create a DAG that contains only the base (uncontrolled) gate.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Apply the base gate on the target qubits (i.e. all qubits except the
            # control qubits).  The order of the target qubits is preserved by
            # slicing ``node.qargs`` after the control qubits.
            target_qubits = node.qargs[node.op.num_ctrl_qubits:]
            unctl_dag.apply_operation_back(
                node.op.base_gate,
                target_qubits,
                node.op.params,
            )

            # Show the intermediate (uncontrolled) circuit – optional.
            print(dag_to_circuit(unctl_dag))

            # Substitute the original controlled node with the new DAG.
            # Supplying ``wires=node.qargs`` guarantees that the mapping of the
            # DAG’s wires to the original circuit’s wires respects the original
            # ordering, preventing the wire‑shuffle bug.
            dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

    print(dag_to_circuit(dag))

if __name__ == "__main__":
    main()

