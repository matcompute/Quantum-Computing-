from qiskit import QuantumCircuit
import numpy as np

def apply_bit_flip(qc, qubit, p):
    if np.random.random() < p:
        qc.x(qubit)

def apply_phase_flip(qc, qubit, p):
    if np.random.random() < p:
        qc.z(qubit)

def apply_bit_phase_flip(qc, qubit, p):
    if np.random.random() < p:
        qc.y(qubit)

def apply_channel_errors(circuits, error_type, p):
    noisy_circuits = []
    for qc in circuits:
        noisy_qc = qc.copy()
        if error_type == 'bit_flip':
            apply_bit_flip(noisy_qc, 0, p)
        elif error_type == 'phase_flip':
            apply_phase_flip(noisy_qc, 0, p)
        elif error_type == 'both':
            apply_bit_phase_flip(noisy_qc, 0, p)
        noisy_circuits.append(noisy_qc)
    return noisy_circuits