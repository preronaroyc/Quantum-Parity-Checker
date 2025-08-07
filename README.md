# 25‑Qubit Quantum Parity Checker

This repository conatins a **25‑qubit quantum parity checker** programmed in Python implemented in Qiskit’s **AerSimulator** . The program computes whether the number of `1`s in a 25‑bit input string is **even** (parity = 0) or **odd** (parity = 1). 
For this, a quantum circuit is constructed where the 25 **data qubits** are the CNOT controls, and a single **ancilla qubit** is the target. The output from the ancilla qubit is measured to check parity.


