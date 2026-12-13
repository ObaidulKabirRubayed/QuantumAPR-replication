from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# -------------------------------------------------------------------------
# Build a 3‑qubit GHZ state and then create a controlled version of it.
# -------------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                       # 1‑control version of GHZ

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])          # control on qr[3]

print("Original circuit with control:")
print(circuit)

# -------------------------------------------------------------------------
# Convert to a DAG and replace the controlled gate with an uncontrolled
# version that keeps the control wire idle.
# -------------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Create a temporary DAG that contains only the base (uncontrolled) gate.
        # The DAG must still have all registers so that the wire ordering is
        # preserved when we substitute it back.
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate on the *target* qubits (those after the control
        # qubits).  The control qubits remain untouched, i.e. they are idle.
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits :],
            node.op.params,
        )

        # Substitute the original controlled node with the new DAG.
        # By passing ``wires=node.qargs`` we force the substitution to map the
        # wires of ``unctl_dag`` onto the exact wire ordering of the original
        # node, preventing the undesired wire shuffling.
        dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

print("\nCircuit after removing the control:")
print(dag_to_circuit(dag))

