import qiskit as qk
from qiskit.ignis.mitigation import *
qreg = qk.QuantumRegister(7)
layout = {qreg[0]: 12, 
          qreg[1]: 11,
          qreg[2]: 13, 
          qreg[3]: 17, 
          qreg[4]: 14, 
          qreg[5]: 12, 
          qreg[6]: 6}

    ########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

    # This line below is causing error if I add "initial_layout" in both qk.compiler.transpile and qk.execute
qc = qk.QuantumCircuit(qreg)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()
transpiled_qc = qk.compiler.transpile(qc, initial_layout=layout)
qk.execute(transpiled_qc, backend=qk.Aer.get_backend('qasm_simulator'))

