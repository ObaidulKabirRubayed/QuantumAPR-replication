from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a simple GHZ circuit and add a control to it.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                     # a 4‑qubit controlled‑GHZ gate
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])        # ctrl on qubit 3, targets 1‑0‑2

print("Original circuit:")
print(circuit)

# ----------------------------------------------------------------------
# Convert the circuit to a DAG and replace every ControlledGate node with
# the underlying (un‑controlled) gate, keeping the original qubit ordering.
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    # Only act on nodes that are a ControlledGate (i.e. our controlled‑GHZ)
    if isinstance(node.op, ControlledGate):
        # ------------------------------------------------------------------
        # Create a fresh DAG that will hold the base (uncontrolled) gate.
        # ------------------------------------------------------------------
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Qubits that the base gate should act on (the target qubits only)
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]

        # Apply the base gate to those target qubits inside the new DAG.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qargs,
            node.op.params,
        )

        # ------------------------------------------------------------------
        # Substitute the original controlled node with the new DAG.  The
        # `wires` argument tells Qiskit how the qubits of `unctl_dag` map
        # to the qubits of the original circuit, preserving the original
        # ordering and preventing any wire shuffling.
        # ------------------------------------------------------------------
        dag.substitute_node_with_dag(node, unctl_dag, wires=target_qargs)

print("\nCircuit after removing the control:")
print(dag_to_circuit(dag))

