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
        # Create a sub-DAG with the same wire objects to preserve wire mapping
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base (uncontrolled) gate to the target qubits only
        unctl_dag.apply_operation_back(
            node.op.base_gate,
            node.qargs[node.op.num_ctrl_qubits:],
            node.op.params
        )

        # Explicitly map sub-DAG wires to themselves to avoid wire shuffling
        wires_map = {q: q for q in unctl_dag.qubits}
        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag, wires=wires_map)

print(dag_to_circuit(dag))

