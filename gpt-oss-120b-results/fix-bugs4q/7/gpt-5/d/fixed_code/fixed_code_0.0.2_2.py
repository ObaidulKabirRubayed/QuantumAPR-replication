from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a GHZ state, then turn it into a controlled‑GHZ (cghz) gate.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                     # controlled‑GHZ (1 control + 3 targets)

# Append the controlled gate to a 4‑qubit circuit.  The first qubit (index 3)
# is the control; the remaining three are the GHZ targets.
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

# ----------------------------------------------------------------------
# Convert to a DAG and replace the controlled node with its underlying gate.
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # ------------------------------------------------------------------
        # Build a temporary DAG that contains only the *uncontrolled* (base)
        # version of the gate.  The DAG must have the same number of wires as
        # the original node so that `substitute_node_with_dag` can keep the
        # wire ordering intact.
        # ------------------------------------------------------------------
        unctl_dag = DAGCircuit()

        # Copy all quantum registers from the original dag.  This preserves the
        # exact register objects and their order.
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate on the *target* qubits (i.e. the qubits that are
        # not controls).  `node.op.num_ctrl_qubits` tells us how many leading
        # qubits in `node.qargs` are controls.
        target_qargs = node.qargs[node.op.num_ctrl_qubits:]
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qargs,
            node.op.params,
        )

        # Show the intermediate (uncontrolled) circuit – useful for debugging.
        print("\nUncontrolled sub‑circuit:")
        print(dag_to_circuit(unctl_dag))

        # Substitute while explicitly passing the original wire list.  This
        # prevents Qiskit from re‑ordering the wires (the original bug).
        dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

print("\nCircuit after substitution:")
print(dag_to_circuit(dag))

