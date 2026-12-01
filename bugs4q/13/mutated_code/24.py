from qiskit import QuantumCircuit

def main():
    qc = QuantumCircuit(3)
    
    outer_level = QuantumCircuit(2, name='outer')
    inner_level = QuantumCircuit(2, name='inner')
    __qmutpy_qmi_func__(inner_level, 0)
    outer_level.append(inner_level, [0, 1])
    
    qc.append(outer_level.control(), [0, 1, 2])

if __name__ == '__main__':
    main()
def __qmutpy_qmi_func__(circ, qubit):
    circ.x(qubit)
    measur_cr = ClassicalRegister(circ.num_qubits)
    circ.add_register(measur_cr)
    circ.measure(qubit, measur_cr)