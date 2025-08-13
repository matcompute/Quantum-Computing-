import numpy as np

def calculate_rmis(alice_key, bob_key):
    mismatches = sum(a != b for a, b in zip(alice_key, bob_key))
    return mismatches / len(alice_key) if alice_key else 0

def calculate_pund(alice_key, bob_key, eve_key, k_fraction):
    sample_size = int(len(alice_key) * k_fraction)
    if sample_size == 0:
        return 0
        
    indices = np.random.choice(len(alice_key), sample_size, replace=False)
    undetected = 0
    
    for i in indices:
        # Eve is undetected if Alice and Bob agree, but Eve's bit differs
        if alice_key[i] == bob_key[i] and bob_key[i] != eve_key[i]:
            undetected += 1
            
    return undetected / sample_size