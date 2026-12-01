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

    print(circuit)

    dag = circuit_to_dag(circuit)
    unctl_dag = None
    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build a temporary DAG whose wire order matches node.qargs order
            # to preserve the original mapping during substitution.
            unctl_dag = DAGCircuit()
            tmp_qreg = QuantumRegister(len(node.qargs), 'tmp')
            unctl_dag.add_qreg(tmp_qreg)

            # Apply the base (uncontrolled) gate on the target wires
            target_wires = [tmp_qreg[i] for i in range(node.op.num_ctrl_qubits, len(node.qargs))]
            unctl_dag.apply_operation_back(node.op.base_gate, target_wires, node.op.params)

            print(dag_to_circuit(unctl_dag))

            # Explicitly map the temporary DAG wires to the node's qargs to avoid reordering.
            wire_map = {tmp_qreg[i]: node.qargs[i] for i in range(len(node.qargs))}
            dag.substitute_node_with_dag(node, unctl_dag, wires=wire_map)

    print(dag_to_circuit(dag))
    return circuit, unctl_dag, dag


if __name__ == "__main__":
    main()

