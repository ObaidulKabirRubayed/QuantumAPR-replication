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
        # Build a replacement DAG with the same registers to keep qubit identities
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate only on the target qubits (drop the controls)
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits:],
            node.op.params
        )
        print(dag_to_circuit(unctl_dag))

        # Map wires explicitly to avoid reordering/shuffling by substitute_node_with_dag
        wire_map = {q: q for q in unctl_dag.qubits}
        wire_map.update({c: c for c in unctl_dag.clbits})
        dag.substitute_node_with_dag(node, unctl_dag, wires=wire_map)

print(dag_to_circuit(dag))

