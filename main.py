# Importing libraries
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import numpy as np
import matplotlib.pyplot as plt

# Ask user for a 25-bit string
bitstring_input = input("Enter a 25-bit string (only 0s and 1s): ").strip()

# Validate length
if len(bitstring_input) != 25:
    raise ValueError("You must enter exactly 25 bits.")

# Validate characters
if not all(ch in '01' for ch in bitstring_input):
    raise ValueError("Only '0' and '1' are allowed.")

# Convert to list of integers
data_bits = [int(ch) for ch in bitstring_input]

# Determining true parity
true_parity = sum(data_bits) % 2
print("Input bitstring:", data_bits)
print("True parity (0=even, 1=odd):", true_parity)

# Build the circuit
n_data = 25
ancilla_index = n_data
qc = QuantumCircuit(n_data + 1, 1)  # +1 for ancilla, 1 classical bit for measurement

# Initialize data qubits according to the input bits
for i, bit in enumerate(data_bits):
    if bit == 1:
        qc.x(i)  # Flip to |1> if classical bit is 1

# Apply CNOT from each data qubit to ancilla
for i in range(n_data):
    qc.cx(i, ancilla_index)

# Measure the ancilla into classical bit 0
qc.measure(ancilla_index, 0)

# Visualize the circuit
print("\nCircuit diagram:")
print(qc.draw())

# Run simulation
sim = Aer.get_backend("aer_simulator")

# Transpile the circuit for the simulator
qc_t = transpile(qc, sim)

# Run the circuit
shots = input("Enter the number of shots:")
job = sim.run(qc_t, shots=shots)
result = job.result()

# Get counts
counts_perfect = result.get_counts()
print("Simulation results:", counts_perfect)

# Plot histogram
plot_histogram(counts_perfect)
plt.show()