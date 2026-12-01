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
        # Build a replacement DAG with the same qubits as the node spans
        unctl_dag = DAGCircuit()
        # Add only the qregs used by the node
        for q in node.qargs:
            if q.register.name not in unctl_dag.qregs:
                unctl_dag.add_qreg(q.register)

        # Map (register, index) -> corresponding qubit in the replacement DAG
        sub_qubit_map = {(qbit.register, qbit.index): qbit for qbit in unctl_dag.qubits}

        # Apply the base (uncontrolled) gate on the target qubits within the replacement DAG
        target_sub_qubits = [sub_qubit_map[(q.register, q.index)]
                             for q in node.qargs[node.op.num_ctrl_qubits:]]
        unctl_dag.apply_operation_back(node.op.base_gate, target_sub_qubits, node.op.params)

        # Explicit wires mapping to preserve the original qarg ordering
        wires = {sub_qubit_map[(q.register, q.index)]: q for q in node.qargs}

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag, wires=wires)

print(dag_to_circuit(dag))

