from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a GHZ state and create a controlled version of it.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                     # add one control qubit
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])        # ctrl + target order

print(circuit)

# ----------------------------------------------------------------------
# Replace the controlled gate with its uncontrolled version while keeping
# the original wire ordering.  The original implementation duplicated the
# DAG creation and used the target qubits in the order they were supplied,
# which resulted in a shuffled layout.  The fix creates a single DAG, adds
# the registers once, and applies the base gate to the *sorted* target
# qubits (by their register index) so that the wiring matches the original
# GHZ definition.
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Determine the target qubits of the uncontrolled gate.
        # Sort them by their index to preserve the original qubit ordering.
        target_qubits = sorted(
            node.qargs[node.op.num_ctrl_qubits :],
            key=lambda qb: qb.index,
        )

        # Create a temporary DAG that contains only the base (uncontrolled) gate.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Add the base gate to the temporary DAG using the correctly ordered qubits.
        unctl_dag.apply_operation_back(
            node.op.base_gate, target_qubits, node.op.params
        )

        # Optional: show the intermediate circuit for debugging.
        print(dag_to_circuit(unctl_dag))

        # Substitute the original controlled node with the new DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

# Final circuit after the substitution.
print(dag_to_circuit(dag))

