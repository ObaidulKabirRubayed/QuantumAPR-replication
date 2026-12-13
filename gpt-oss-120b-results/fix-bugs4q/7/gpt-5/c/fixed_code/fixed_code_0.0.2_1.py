from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build a GHZ gate and its controlled version
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Create a circuit that contains the controlled GHZ
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])   # control on qr[3], targets on qr[1], qr[0], qr[2]

print(circuit)

# Convert to a DAG and replace the controlled node with an uncontrolled version
dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # -----------------------------------------------------------------
        # Build a DAG that contains only the base (uncontrolled) gate.
        # The target qubits must be ordered as they appear in the original
        # (uncontrolled) gate, i.e. by their register index.  The original
        # code used the order supplied in ``node.qargs`` which could be
        # shuffled, causing the wires to be permuted after substitution.
        # -----------------------------------------------------------------
        # Extract the target qubits (skip control qubits)
        target_qargs = node.qargs[node.op.num_ctrl_qubits :]

        # Sort the target qubits to their natural order (by register name & index)
        target_qargs = sorted(
            target_qargs, key=lambda q: (q.register.name, q.index)
        )

        # Create a fresh DAG for the uncontrolled gate
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Add the base gate on the correctly ordered target qubits
        unctl_dag.apply_operation_back(
            node.op.base_gate, target_qargs, node.op.params
        )

        # Replace the controlled node with the new DAG
        dag.substitute_node_with_dag(node, unctl_dag)

# Convert the final DAG back to a circuit and print it
print(dag_to_circuit(dag))

