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

    dag = circuit_to_dag(circuit)
    unctl_str = None

    for node in dag.topological_op_nodes():
        if isinstance(node.op, ControlledGate):
            # Build an un-controlled DAG only for the base gate qubits
            unctl_dag = DAGCircuit()
            tmp_qr = QuantumRegister(node.op.base_gate.num_qubits, 'tmp')
            unctl_dag.add_qreg(tmp_qr)

            # Apply the base gate to the temporary wires (no classical args)
            unctl_dag.apply_operation_back(node.op.base_gate, list(tmp_qr))

            # Record its circuit string for return
            unctl_str = str(dag_to_circuit(unctl_dag))

            # Map the temporary wires to the original node's target wires (preserving order)
            target_qargs = node.qargs[node.op.num_ctrl_qubits:]
            wires = dict(zip(unctl_dag.qubits, target_qargs))

            # Substitute with explicit wire mapping to avoid wire shuffling
            dag.substitute_node_with_dag(node, unctl_dag, wires=wires)
            break

    final_circuit = dag_to_circuit(dag)
    return str(circuit), unctl_str, str(final_circuit)


if __name__ == "__main__":
    ret1, ret2, ret3 = main()
    print(ret1)
    print(ret2)
    print(ret3)

