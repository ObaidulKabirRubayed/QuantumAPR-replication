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
        # Build a temporary DAG whose wire order matches the node's qargs order.
        # substitute_node_with_dag maps wires positionally, so we create a fresh
        # register with the same number of qubits as the node and place the base
        # gate on the target positions (skipping the controls).
        unctl_dag = DAGCircuit()
        tmp_qreg = QuantumRegister(node.op.num_qubits, 'q')
        unctl_dag.add_qreg(tmp_qreg)

        # Apply the base gate on the target wires (after the control wires).
        target_qubits = [tmp_qreg[i] for i in range(node.op.num_ctrl_qubits, node.op.num_qubits)]
        unctl_dag.apply_operation_back(node.op.base_gate, target_qubits, [])

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))

