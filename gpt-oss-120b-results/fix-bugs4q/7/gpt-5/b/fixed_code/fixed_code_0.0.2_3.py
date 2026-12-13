from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.circuit.library import IGate  # Identity gate for idle wires
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a GHZ state and then make a controlled version of it.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])  # ctrl on qubit 3, targets on 1,0,2

print("Original circuit:")
print(circuit)

# ----------------------------------------------------------------------
# Walk through the DAG, find controlled gates and replace them with a DAG
# that contains the *uncontrolled* base gate plus an idle wire for each
# control qubit.  The order of the wires is preserved (controls first,
# then the original target qubits).
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Number of control qubits
        n_ctrl = node.op.num_ctrl_qubits
        # Qubits that act as controls
        ctrl_qubits = node.qargs[:n_ctrl]
        # Qubits that act as targets for the base gate
        target_qubits = node.qargs[n_ctrl:]

        # Build a new DAG that mirrors the original registers
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Insert an Identity gate on every control qubit so that the wire
        # is retained (this prevents the wire‑shuffle bug).
        for q in ctrl_qubits:
            unctl_dag.apply_operation_back(IGate(), [q], [])

        # Append the original (uncontrolled) gate on the target qubits.
        unctl_dag.apply_operation_back(
            node.op.base_gate, target_qubits, node.op.params
        )

        # Debug output – shows the intermediate DAG before substitution.
        print("\nIntermediate (uncontrolled) sub‑circuit:")
        print(dag_to_circuit(unctl_dag))

        # Replace the controlled node with the newly built DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print("\nFinal circuit after substitution:")
print(dag_to_circuit(dag))

