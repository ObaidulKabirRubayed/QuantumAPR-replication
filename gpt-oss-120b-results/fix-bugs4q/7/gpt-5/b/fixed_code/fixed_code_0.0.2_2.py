from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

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
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Build a replacement DAG that has the *same* ordering of qubits as the
        # original controlled node (control qubit first, then the target qubits).
        # This keeps the idle (control) wire in its original position.
        unctl_dag = DAGCircuit()
        # Add the qubits in the exact order they appear in the node.
        for q in node.qargs:
            unctl_dag.add_qubit(q)

        # Apply the base (uncontrolled) gate only to the target qubits.
        target_qargs = node.qargs[node.op.num_ctrl_qubits:]
        unctl_dag.apply_operation_back(node.op.base_gate,
                                        target_qargs,
                                        node.op.params)

        # Show the intermediate circuit (optional, kept for debugging).
        print(dag_to_circuit(unctl_dag))

        # Replace the controlled node with the newly built DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))

