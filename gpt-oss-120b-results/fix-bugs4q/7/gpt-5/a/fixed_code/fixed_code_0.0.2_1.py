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
        # The first `num_ctrl_qubits` qargs are the control qubits.
        # The remaining qargs are the target qubits, which we want to keep
        # in the *original* order of the base gate.
        target_qargs = node.qargs[node.op.num_ctrl_qubits:]

        # Build a new DAG that has the same registers (and therefore the same
        # wire ordering) as the original DAG, but only applies the *base*
        # gate to the target qubits.  The control qubits are left idle, which
        # preserves their position in the circuit and prevents wire shuffling.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate on the target qubits in the correct order.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qargs,
            node.op.params,
        )

        # Show the temporary (uncontrolled) sub‑circuit – useful for debugging.
        print(dag_to_circuit(unctl_dag))

        # Replace the controlled node with the newly built uncontrolled DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))

