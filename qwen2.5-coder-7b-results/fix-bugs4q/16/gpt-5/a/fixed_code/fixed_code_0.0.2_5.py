from qiskit import *

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)
ghz.measure(qr, cr)
result = ghz.simulate().result()
print(result.get_statevector(ghz))

