def generate_spn_lat():
    # The 4-bit S-box given in the assignment
    sbox = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
    
    n = 4          # 4-bit S-box
    size = 2**n    # 16 possible values (0 to 15)
    
    # Initialize a 16x16 LAT with zeros
    lat = [[0 for _ in range(size)] for _ in range(size)]
    
    # Helper function to calculate the bitwise dot product
    def dot_product(mask, value):
        return bin(mask & value).count('1') % 2
    
    # Iterate through all possible input masks (a) and output masks (b)
    for a in range(size):
        for b in range(size):
            matches = 0
            
            # Check all possible inputs x
            for x in range(size):
                if dot_product(a, x) == dot_product(b, sbox[x]):
                    matches += 1
            
            # LAT entry = (#matches - 2^(n-1))
            lat[a][b] = matches - (size // 2)
            
    return lat

def print_lat(lat):
    # Print column headers in Hex
    print("     ", end="")
    for i in range(16):
        print(f"{i:3X}", end="")
    print("\n" + "-" * 56)
    
    # Print row headers and table values
    for a in range(16):
        print(f" {a:2X} |", end="")
        for b in range(16):
            val = lat[a][b]
            # Print with + sign if > 0, normal string formatting otherwise
            if val > 0:
                print(f" +{val}", end="")
            elif val < 0:
                print(f" {val}", end="")
            else:
                print(f"  0", end="")
        print()

# Run the generation and print the table
lat_table = generate_spn_lat()
print_lat(lat_table)
