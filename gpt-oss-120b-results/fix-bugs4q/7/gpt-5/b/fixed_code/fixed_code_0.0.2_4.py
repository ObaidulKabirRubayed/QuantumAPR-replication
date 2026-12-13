from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# ----------------------------------------------------------------------
# Build a three‑qubit GHZ gate and its controlled version.
# ----------------------------------------------------------------------
qr = QuantumRegister(4, "qr")
ghz_circuit = QuantumCircuit(3, name="ghz")
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)                     # one control qubit + three targets

# Place the controlled gate on the circuit.  The first qubit (index 3)
# is the control; the remaining three are the GHZ targets.
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

# ----------------------------------------------------------------------
# Convert to a DAG and replace every ControlledGate with its
# uncontrolled base gate, keeping the original wire order.
# ----------------------------------------------------------------------
dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Create an empty DAG that will host the uncontrolled version.
        unctl_dag = DAGCircuit()
        # Copy the quantum registers from the original DAG so that the
        # wire ordering is identical.
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base (uncontrolled) gate on the target qubits only.
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            target_qargs,
            node.op.params,
        )

        # Substitute the controlled node with the new DAG.  By providing
        # `wires=node.qargs` we guarantee that the control qubit stays as an
        # idle wire and that the target qubits retain their original order.
        dag.substitute_node_with_dag(node, unctl_dag, wires=node.qargs)

# The final circuit should show the GHZ gate on the three target wires,
# while the original control wire is left idle.
print(dag_to_circuit(dag))

