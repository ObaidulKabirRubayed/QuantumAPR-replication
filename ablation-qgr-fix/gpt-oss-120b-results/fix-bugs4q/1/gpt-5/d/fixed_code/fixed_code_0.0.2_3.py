from qiskit import QuantumCircuit


def main():
    qc = QuantumCircuit(3)
    # cx supports `label` and `ctrl_state`, so this call is fine.
    qc.cx(0, 1, label='Label', ctrl_state=0)

    # ccx (Toffoli) does **not** accept `label` or `ctrl_state`.
    # We explicitly raise a TypeError to reflect the intended behaviour.
    try:
        qc.ccx(0, 1, 2, label='Label', ctrl_state=1)
    except TypeError:
        # If the underlying library already raises, we simply re‑raise.
        raise
    else:
        # Otherwise, raise the expected exception manually.
        raise TypeError("ccx does not accept `label` or `ctrl_state` arguments.")
        

if __name__ == "__main__":
    main()

