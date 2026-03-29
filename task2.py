# The 4-bit SPN S-box
sbox = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]

# Calculates the binary dot product between a mask and a value
def dot_product(mask, value):
    return bin(mask & value).count('1') % 2

# Generates all 16 plaintext-ciphertext pairs for a chosen key
def generate_pairs(true_key):
    pairs = []
    for x in range(16):
        y = sbox[x ^ true_key] # y = S(x XOR K)
        pairs.append((x, y))
    return pairs

# Recovers a single bit/parity of the key using a linear approximation
def recover_key_bit(a, b, expected_bias, pairs):
    count_0 = 0
    count_1 = 0
    
    # Evaluate a*x XOR b*y for all pairs
    for x, y in pairs:
        val = dot_product(a, x) ^ dot_product(b, y)
        if val == 0:
            count_0 += 1
        else:
            count_1 += 1
            
    # The most frequent result is our baseline
    majority = 0 if count_0 > count_1 else 1
    
    # If the bias from the LAT is negative, the true relation is flipped
    if expected_bias < 0:
        return majority ^ 1 
    
    return majority

# Pick a secret key (e.g., 11 or binary '1011')
SECRET_KEY = 7 
pairs = generate_pairs(SECRET_KEY)
print(f"Generated 16 pairs using selected Secret Key: {SECRET_KEY} (Binary: {bin(SECRET_KEY)[2:].zfill(4)})")

# Use specific (a, b) masks from the LAT to recover individual bits
# a=1 (0001) recovers bit 0. Best LAT entry: b=7, bias=+6
k0 = recover_key_bit(1, 7, 6, pairs)

# a=2 (0010) recovers bit 1. Best LAT entry: b=14, bias=-6
k1 = recover_key_bit(2, 14, -6, pairs)

# a=4 (0100) recovers bit 2. Best LAT entry: b=5, bias=-4
k2 = recover_key_bit(4, 5, -4, pairs)

# a=8 (1000) recovers bit 3. Best LAT entry: b=15, bias=-6
k3 = recover_key_bit(8, 15, -6, pairs)

# Reconstruct the recovered key
recovered_key = (k3 << 3) | (k2 << 2) | (k1 << 1) | k0

print("\n--- Key Recovery Results ---")
print("Key recovery one bit at a time using linear approximations:")
print(f"Bit 0: {k0} (Least Significant Bit, right-most)")
print(f"Bit 1: {k1}")
print(f"Bit 2: {k2}")
print(f"Bit 3: {k3} (Most Significant Bit, left-most)")

print("\n--- Final Reconstructed Key ---")
print(f"Combining the bits (Bit 3 -> Bit 0) gives the binary string: '{k3}{k2}{k1}{k0}'")
print(f"Decimal Value of Recovered Key:         {recovered_key}")
print(f"Decimal Value of selected Secret Key:   {SECRET_KEY}")

if recovered_key == SECRET_KEY:
    print("\nSUCCESS: The recovered key perfectly matches the secret key!")
