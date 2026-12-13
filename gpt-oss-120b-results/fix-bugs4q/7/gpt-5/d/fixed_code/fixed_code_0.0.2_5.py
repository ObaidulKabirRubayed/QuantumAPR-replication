from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a simple 3‑qubit GHZ state and then add a single control qubit.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

# Turn the GHZ circuit into a gate and add a control.
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)          # 1 control qubit

# Attach the controlled‑GHZ gate to a 4‑qubit circuit.
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])   # control on qr[3]

print("Original circuit:")
print(circuit)

# ---------------------------------------------------------------
# Replace the controlled gate with an uncontrolled version.
# ---------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    # We only act on controlled gates.
    if isinstance(node.op, ControlledGate):
        # Qubits that belong to the uncontrolled part of the gate.
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]

        # Build a temporary DAG that contains only the base (uncontrolled) gate.
        # The DAG must have the same quantum registers as the original DAG.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Append the base gate to the temporary DAG on the target qubits.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qargs,
            node.op.params,
        )

        # Optional: display the intermediate (uncontrolled) circuit.
        print("\nUncontrolled sub‑circuit:")
        print(dag_to_circuit(unctl_dag))

        # Substitute the original controlled node with the temporary DAG.
        dag.substitute_node_with_dag(node, unctl_dag)

print("\nCircuit after substitution:")
print(dag_to_circuit(dag))

