from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit


def main():
    qr = QuantumRegister(4, 'qr')
    ghz_circuit = QuantumCircuit(3, name='ghz')
    ghz_circuit.h(0)
    ghz_circuit.cx(0, 1)
    ghz_circuit.cx(1, 2)
    ghz = ghz_circuit.to_gate()
    cghz = ghz.control(1)
    circuit = QuantumCircuit(qr)
    circuit.append(cghz, [3, 1, 0, 2])

    ret1 = str(circuit)

    dag = circuit_to_dag(circuit)
    unctl_dag = None
    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build a sub-DAG with the same registers to host the base (uncontrolled) gate.
            unctl_dag = DAGCircuit()
            for qreg in dag.qregs.values():
                unctl_dag.add_qreg(qreg)

            # Apply the base gate to the target qubits (exclude control qubits).
            target_qargs = node.qargs[node.op.num_ctrl_qubits:]
            unctl_dag.apply_operation_back(node.op.base_gate, target_qargs, node.op.params)

            # Preserve wire order: map sub-DAG wires explicitly to the node's wires.
            wire_map = {q: w for q, w in zip(unctl_dag.qubits, node.qargs)}
            dag.substitute_node_with_dag(node, unctl_dag, wires=wire_map)
            break

    ret2 = str(dag_to_circuit(unctl_dag)) if unctl_dag is not None else ""
    ret3 = str(dag_to_circuit(dag))
    return ret1, ret2, ret3


if __name__ == "__main__":
    r1, r2, r3 = main()
    print(r1)
    print(r2)
    print(r3)

