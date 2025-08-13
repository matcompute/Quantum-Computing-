from bb84.core import BB84
import numpy as np

class Eavesdropper(BB84):
    def intercept_resend(self, circuits, p=0):
        bb84 = BB84()
        eve_bases = self.generate_random_bases(len(circuits))
        # Store Eve's bits for later analysis
        self.eve_bits = bb84.measure_qubits(circuits, eve_bases)
        
        # Prepare new qubits with possible errors
        new_circuits = bb84.prepare_qubits(self.eve_bits, eve_bases)
        if p > 0:
            from bb84.noise_models import apply_channel_errors
            new_circuits = apply_channel_errors(new_circuits, 'bit_flip', p)
            
        return new_circuits, eve_bases