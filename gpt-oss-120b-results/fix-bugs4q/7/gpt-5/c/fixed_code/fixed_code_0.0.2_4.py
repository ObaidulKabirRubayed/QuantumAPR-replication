from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build a 3‑qubit GHZ gate and then control it with one extra qubit.
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Append the controlled gate.  The order of qubits is:
#   [control, target0, target1, target2]
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

# Convert to a DAG so we can replace the controlled node.
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    # We only act on controlled‑gate nodes.
    if isinstance(node.op, ControlledGate):
        # -----------------------------------------------------------------
        # Build a DAG that contains the *uncontrolled* version of the gate.
        # The target qubits must appear in the order expected by the base
        # gate (i.e. the original GHZ ordering).  When the controlled gate
        # was appended we gave the targets in a scrambled order, so we sort
        # them by their index in the underlying register before inserting the
        # base gate.
        # -----------------------------------------------------------------
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]  # non‑control qubits
        target_qargs = sorted(target_qargs, key=lambda qb: qb.index)

        # Create a fresh DAG that contains the same registers as the original.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Insert the base (uncontrolled) gate on the correctly ordered targets.
        unctl_dag.apply_operation_back(
            node.op.base_gate, target_qargs, node.op.params
        )

        # Replace the controlled node with the new DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

# The final circuit should have the control removed and the GHZ gate
# correctly placed on qubits 0, 1, 2, leaving qubit 3 idle.
print(dag_to_circuit(dag))

