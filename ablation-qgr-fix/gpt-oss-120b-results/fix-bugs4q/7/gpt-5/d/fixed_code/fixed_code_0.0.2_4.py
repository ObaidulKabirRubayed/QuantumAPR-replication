from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Create a 3‑qubit GHZ state and turn it into a controlled gate
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Append the controlled gate to the circuit (control on qubit 3)
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

# Convert to a DAG for manipulation
dag = circuit_to_dag(circuit)

# Iterate over all operation nodes; when we find a ControlledGate we replace it
# with a DAG that contains only the underlying (uncontrolled) gate.
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Build a temporary DAG that has the same registers as the original circuit
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base (uncontrolled) gate on the target qubits.
        # The control qubits are simply left untouched, effectively becoming idle.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits :],
            node.op.params,
        )
        print(dag_to_circuit(unctl_dag))

        # Substitute the original controlled node with the new DAG.
        # The wire_map preserves the original ordering of qubits.
        wire_map = {qb: qb for qb in node.qargs}
        dag.substitute_node_with_dag(node, unctl_dag, wire_map=wire_map)

# Convert the transformed DAG back to a circuit and display it
print(dag_to_circuit(dag))

