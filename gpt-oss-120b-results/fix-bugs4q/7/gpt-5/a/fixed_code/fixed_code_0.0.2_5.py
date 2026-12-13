from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build a 3‑qubit GHZ state and turn it into a controlled gate.
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Append the controlled GHZ gate to a 4‑qubit circuit.
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

# Convert the circuit to a DAG so that we can manipulate its nodes.
dag = circuit_to_dag(circuit)

# Walk over the DAG nodes. For each ControlledGate we replace it with a
# temporary DAG that contains the *un‑controlled* version of the gate.
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Create a fresh DAG that will hold the base (un‑controlled) gate.
        unctl_dag = DAGCircuit()

        # Copy the quantum registers from the original DAG. This preserves the
        # ordering of the wires, ensuring that the control qubit stays in its
        # original position (as an idle wire) after the substitution.
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Identify the target qubits (i.e. the qubits that are *not* controls).
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]

        # Insert the base gate on the target qubits. The control qubits are
        # intentionally left untouched, which makes them idle wires in the
        # resulting circuit.
        unctl_dag.apply_operation_back(
            node.op.base_gate, target_qargs, node.op.params
        )

        # Replace the original controlled‑gate node with the newly created DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

# Convert the modified DAG back to a QuantumCircuit and display it.
print(dag_to_circuit(dag))

