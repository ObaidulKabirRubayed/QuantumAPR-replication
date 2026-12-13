from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build a simple GHZ state and promote it to a controlled gate
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Create a circuit that uses the controlled GHZ on qubits [3, 1, 0, 2]
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

# Convert to a DAG so we can manipulate the nodes
dag = circuit_to_dag(circuit)

# Iterate over all operation nodes and replace any ControlledGate
# with a temporary DAG that contains only the underlying (uncontrolled) gate.
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # The base gate without controls
        base_gate = node.op.base_gate

        # Qubits that belong to the base gate (i.e. all qubits except the control ones)
        target_qubits = node.qargs[node.op.num_ctrl_qubits :]

        # Build a temporary circuit that contains the base gate on its own wires.
        # The order of wires in this temporary circuit is exactly the order of
        # target_qubits; the control qubits are deliberately omitted – they will
        # stay as idle wires after substitution.
        temp_circ = QuantumCircuit(len(target_qubits))
        temp_circ.append(base_gate, list(range(len(target_qubits))), base_gate.params)

        # Convert that circuit to a DAG
        subdag = circuit_to_dag(temp_circ)

        # For debugging: show the circuit that will replace the controlled node
        print("\nUncontrolled replacement circuit:")
        print(dag_to_circuit(subdag))

        # Substitute the controlled node with the uncontrolled sub‑DAG.
        # `wires=node.qargs` tells Qiskit to map the wires of `subdag` onto the
        # original node's qubits, keeping the control qubits idle and preserving
        # the original ordering of the target qubits.
        dag.substitute_node_with_dag(node, subdag, wires=node.qargs)

print("\nCircuit after substitution:")
print(dag_to_circuit(dag))

