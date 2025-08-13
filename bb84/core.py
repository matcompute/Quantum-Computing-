from qiskit import QuantumCircuit
from qiskit_aer import Aer
import numpy as np

class BB84:
    def __init__(self, key_length=300):
        self.key_length = key_length
        self.backend = Aer.get_backend('aer_simulator')
    
    def generate_random_bits(self, size):
        return np.random.randint(2, size=size)
    
    def generate_random_bases(self, size):
        return np.random.randint(2, size=size)  # 0=Z, 1=X
    
    def prepare_qubits(self, bits, bases):
        circuits = []
        for bit, basis in zip(bits, bases):
            qc = QuantumCircuit(1,1)
            if bit == 1:
                qc.x(0)
            if basis == 1:  # X basis
                qc.h(0)
            circuits.append(qc)
        return circuits
    
    def measure_qubits(self, circuits, bases):
        measured_bits = []
        for qc, basis in zip(circuits, bases):
            if basis == 1:  # X basis
                qc.h(0)
            qc.measure(0,0)
            # Modern execution method:
            job = self.backend.run(qc, shots=1)
            result = job.result()
            measured_bits.append(int(next(iter(result.get_counts()))))
        return measured_bits
    
    def sift_keys(self, alice_bases, bob_bases, alice_bits, bob_bits):
        sifted_alice = []
        sifted_bob = []
        for a_base, b_base, a_bit, b_bit in zip(alice_bases, bob_bases, alice_bits, bob_bits):
            if a_base == b_base:
                sifted_alice.append(a_bit)
                sifted_bob.append(b_bit)
        return sifted_alice, sifted_bob