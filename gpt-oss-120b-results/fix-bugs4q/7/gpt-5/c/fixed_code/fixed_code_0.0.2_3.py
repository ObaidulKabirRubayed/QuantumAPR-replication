from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    # -----------------------------------------------------------------
    # Build a 3‑qubit GHZ state and create its controlled version
    # -----------------------------------------------------------------
    qr = QuantumRegister(4, "qr")
    ghz_circuit = QuantumCircuit(3, name="ghz")
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)

    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)                # a single‑control gate

    # Append the controlled gate to a 4‑qubit circuit (qubit 3 is the control)
    circuit = QuantumCircuit(qr)
    circuit.append(cghz, [3, 1, 0, 2])

    # First representation (original circuit with control)
    ret1 = str(circuit)

    # -----------------------------------------------------------------
    # Replace the controlled gate with its uncontrolled version,
    # leaving the control qubit idle.
    # -----------------------------------------------------------------
    dag = circuit_to_dag(circuit)

    # We iterate over a *copy* of the node list because the DAG will be
    # modified inside the loop.
    for node in list(dag.topological_op_nodes()):
        if isinstance(node.op, ControlledGate):
            # Create a fresh DAG that contains all quantum wires of the
            # original circuit.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Apply the *base* (uncontrolled) gate on the target qubits only.
            target_qargs = node.qargs[node.op.num_ctrl_qubits :]
            unctl_dag.apply_operation_back(
                node.op.base_gate, target_qargs, node.op.params
            )

            # Store the intermediate (uncontrolled) circuit representation.
            ret2 = str(dag_to_circuit(unctl_dag))

            # Substitute the controlled node with the new DAG.  The control
            # qubit(s) become idle wires, preserving their original positions.
            dag.substitute_node_with_dag(node, unctl_dag)

    # Final representation (control removed, idle wire kept)
    ret3 = str(dag_to_circuit(dag))
    return ret1, ret2, ret3


if __name__ == "__main__":
    # Simple manual demo
    r1, r2, r3 = main()
    print(r1)
    print(r2)
    print(r3)

