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
        # Build a temporary DAG that has the same qubit ordering as the original node.
        # The control qubits are left idle; the base (uncontrolled) gate is applied on the target qubits.
        unctl_dag = DAGCircuit()
        # Add the quantum wires in the exact order they appear in the node.
        unctl_dag.add_qubits(node.qargs)

        # Apply the underlying (uncontrolled) gate on the target qubits.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits:],
            node.op.params,
        )

        # Replace the controlled node with the newly built DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))

