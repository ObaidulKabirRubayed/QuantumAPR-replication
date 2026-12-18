from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Create a 3‑qubit GHZ gate and then control it with one extra qubit
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Append the controlled‑GHZ to the full 4‑qubit circuit
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

# Convert to a DAG for manipulation
dag = circuit_to_dag(circuit)

# Walk over all operation nodes; when we encounter a controlled gate we
# replace it with a DAG that contains only the underlying (uncontrolled)
# gate acting on the appropriate target qubits.
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Target qubits are those after the control qubits
        target_qubits = node.qargs[node.op.num_ctrl_qubits :]

        # Build a temporary DAG that holds the base (uncontrolled) gate.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Insert the base gate on the target qubits.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qubits,
            node.op.params,
        )

        # Debug printing of the intermediate DAG (optional)
        print(dag_to_circuit(unctl_dag))

        # Replace the controlled node with the new DAG, preserving the
        # original wiring order by explicitly providing the wire map.
        dag.substitute_node_with_dag(node, unctl_dag, wires=target_qubits)

# Convert the modified DAG back to a circuit and display the result.
print(dag_to_circuit(dag))

