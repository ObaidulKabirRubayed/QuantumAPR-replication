from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Build a temporary DAG with the same registers as the main DAG
        # but apply the base gate on the non-control local wires (indices [1:]).
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Place the base (uncontrolled) gate on the last len(base_gate.qubits)
        # local wires of the temporary DAG (i.e., skip the first control wire).
        num_ctrl = node.op.num_ctrl_qubits
        num_base = node.op.base_gate.num_qubits
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            unctl_dag.qubits[num_ctrl:num_ctrl + num_base],
            node.op.params,
        )

        print(dag_to_circuit(unctl_dag))

        # Explicitly map the inner DAG wires to the node's qargs to avoid wire shuffling
        wire_map = {q_inner: q_outer for q_inner, q_outer in zip(unctl_dag.qubits, node.qargs)}
        dag.substitute_node_with_dag(node, unctl_dag, wires=wire_map)

print(dag_to_circuit(dag))

