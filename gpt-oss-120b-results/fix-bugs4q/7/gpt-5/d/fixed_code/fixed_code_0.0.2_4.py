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
        # Build a DAG that contains only the uncontrolled (base) gate.
        unctl_dag = DAGCircuit()
        # Preserve the same quantum registers as the original DAG.
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate on the target qubits (i.e., all qubits except the control).
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits:],
            node.op.params,
        )
        print(dag_to_circuit(unctl_dag))

        # Substitute the controlled node with the new DAG while keeping the original
        # wire ordering.  The explicit `wires` argument maps the DAG's qubits to the
        # original node's qubits, preventing the shuffle observed previously.
        dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

print(dag_to_circuit(dag))

