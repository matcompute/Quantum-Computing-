import matplotlib.pyplot as plt
import numpy as np
from bb84.core import BB84
from bb84.noise_models import apply_channel_errors
from bb84.eavesdrop import Eavesdropper
from bb84.metrics import calculate_rmis, calculate_pund

def simulate_bb84():
    # Initialize with 300 bits
    bb84 = BB84(key_length=300)
    
    # Generate Alice's random bits and bases
    alice_bits = bb84.generate_random_bits(bb84.key_length)
    alice_bases = bb84.generate_random_bases(bb84.key_length)
    
    # Scenario 1: Ideal case
    print("\n=== Scenario 1: Ideal Conditions ===")
    circuits = bb84.prepare_qubits(alice_bits, alice_bases)
    bob_bases = bb84.generate_random_bases(bb84.key_length)
    bob_bits = bb84.measure_qubits(circuits, bob_bases)
    alice_key, bob_key = bb84.sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
    print(f"Key length: {len(alice_key)} bits")
    print(f"Rmis (mismatch ratio): {calculate_rmis(alice_key, bob_key):.4f}")
    
    # Scenario 2: Channel errors
    print("\n=== Scenario 2: Channel Errors ===")
    error_ps = np.linspace(0, 0.5, 20)
    rmis_values = {'bit_flip': [], 'phase_flip': [], 'both': []}
    
    for p in error_ps:
        for error_type in ['bit_flip', 'phase_flip', 'both']:
            noisy_circuits = apply_channel_errors(circuits, error_type, p)
            bob_bits = bb84.measure_qubits(noisy_circuits, bob_bases)
            alice_key, bob_key = bb84.sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
            rmis_values[error_type].append(calculate_rmis(alice_key, bob_key))
    
    plt.figure(figsize=(10,6))
    for error_type, values in rmis_values.items():
        plt.plot(error_ps, values, label=error_type)
    plt.title("Rmis vs Error Probability")
    plt.xlabel("Error Probability (p)")
    plt.ylabel("Mismatch Ratio (Rmis)")
    plt.legend()
    plt.savefig('results/plots/rmis_vs_p.png')
    print("Saved Rmis plot to results/plots/rmis_vs_p.png")
    
    # Scenario 3: Eavesdropping
    print("\n=== Scenario 3: Eavesdropping ===")
    eve = Eavesdropper()
    k_fractions = np.linspace(0.1, 1.0, 10)
    pund_values = []
    
    for k in k_fractions:
        circuits = bb84.prepare_qubits(alice_bits, alice_bases)
        intercepted_circuits, _ = eve.intercept_resend(circuits)
        bob_bits = bb84.measure_qubits(intercepted_circuits, bob_bases)
        alice_key, bob_key = bb84.sift_keys(alice_bases, bob_bases, alice_bits, bob_bits)
        pund_values.append(calculate_pund(alice_key, bob_key, eve.eve_bits, k))
    
    plt.figure(figsize=(10,6))
    plt.plot(k_fractions, pund_values)
    plt.title("Eve's Undetected Probability (Pund)")
    plt.xlabel("Fraction of Key Checked (k)")
    plt.ylabel("Pund")
    plt.savefig('results/plots/pund_vs_k.png')
    print("Saved Pund plot to results/plots/pund_vs_k.png")

if __name__ == "__main__":
    simulate_bb84()