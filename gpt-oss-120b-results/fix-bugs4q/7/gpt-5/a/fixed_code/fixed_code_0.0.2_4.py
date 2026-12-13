from qiskit import QuantumRegister, QuantumCircuit
from qiskit.circuit import ControlledGate, Instruction
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a GHZ state, turn it into a controlled‑gate and append it to a
# 4‑qubit circuit.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                     # a 1‑control version of GHZ
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])        # control on qr[3]

print("Original circuit:")
print(circuit)

# ----------------------------------------------------------------------
# Replace every controlled‑gate node with the underlying (uncontrolled)
# gate while keeping the control qubit as an idle wire.
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # ------------------------------------------------------------------
        # Build a temporary DAG that contains:
        #   * an identity on the control qubit (so the wire is kept)
        #   * the base (uncontrolled) gate acting on the target qubits
        # ------------------------------------------------------------------
        unctl_dag = DAGCircuit()
        # copy the quantum registers from the original DAG
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # 1️⃣  Add a dummy identity operation on the control qubit.
        #     This guarantees that the control qubit appears in the
        #     `input_qubits` list of the DAG and therefore keeps its
        #     original position after substitution.
        control_qubit = node.qargs[: node.op.num_ctrl_qubits]
        if control_qubit:  # there is at least one control
            # Qiskit provides a built‑in identity gate called "id".
            unctl_dag.apply_operation_back(
                Instruction("id", 1, 0),  # a 1‑qubit identity
                control_qubit,
                [],
            )

        # 2️⃣  Apply the base (uncontrolled) gate on the target qubits.
        target_qubits = node.qargs[node.op.num_ctrl_qubits :]
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qubits,
            node.op.params,
        )

        # Show the intermediate (uncontrolled) circuit for debugging.
        print("\nUncontrolled replacement for node:")
        print(dag_to_circuit(unctl_dag))

        # Replace the controlled node with the newly built DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print("\nCircuit after substitution:")
print(dag_to_circuit(dag))

