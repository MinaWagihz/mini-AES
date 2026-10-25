
# Step 3: Nibble Substitution
# Apply the S-box to each nibble of the result from Step 2

s_box = {
    "0000": "1110",
    "0001": "0100",
    "0010": "1101",
    "0011": "0001",
    "0100": "0010",
    "0101": "1111",
    "0110": "1011",
    "0111": "1000",
    "1000": "0011",
    "1001": "1010",
    "1010": "0110",
    "1011": "1100",
    "1100": "0101",
    "1101": "1001",
    "1110": "0000",
    "1111": "0111"
}


def nibble_substitution(binary_plaintext_k0):
    """
    Applies the S-box substitution to each nibble of the input.
    """
    if len(binary_plaintext_k0) != 16:
        raise ValueError("Input must be exactly 16 bits.")

    if any(bit not in (0, 1) for bit in binary_plaintext_k0):
        raise ValueError("Input must contain only 0 and 1.")

    # Split the binary input into 4 nibbles
    nibbles = [
        ''.join(str(bit) for bit in binary_plaintext_k0[i:i + 4])
        for i in range(0, len(binary_plaintext_k0), 4)
    ]

    # Substitute each nibble using the S-box
    substituted_nibbles = [
        s_box[nibble] for nibble in nibbles
    ]

    # Convert the substituted nibbles into a binary list
    substituted_binary = [
        int(bit)
        for nibble in substituted_nibbles
        for bit in nibble
    ]

    return substituted_binary



def single_nibble_substitution(nibble):
    """
    Applies the S-box substitution to a single 4-bit nibble.
    """

    if len(nibble) != 4:
        raise ValueError("Input must be exactly 4 bits.")

    if any(bit not in (0, 1) for bit in nibble):
        raise ValueError("Input must contain only 0 and 1.")

    binary_nibble = ''.join(str(bit) for bit in nibble)

    substituted_nibble = s_box[binary_nibble]

    return [int(bit) for bit in substituted_nibble]

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
# ---------------------------- Nibble Substitution-2 ------------------------------------
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

"""

def nibble_substitution_1(binary_plaintext_k1):


    if len(binary_plaintext_k1) != 16:
        raise ValueError("Input must be exactly 16 bits.")

    if any(bit not in (0, 1) for bit in binary_plaintext_k1):
        raise ValueError("Input must contain only 0 and 1.")

    # Split the binary input into 4 nibbles
    nibbles = [
        ''.join(str(bit) for bit in binary_plaintext_k1[i:i + 4])
        for i in range(0, len(binary_plaintext_k1), 4)
    ]

    # Substitute each nibble using the S-box
    substituted_nibbles = [
        s_box[nibble] for nibble in nibbles
    ]

    # Convert the substituted nibbles into a binary list
    substituted_nibble_2 = [
        int(bit)
        for nibble in substituted_nibbles
        for bit in nibble
    ]

    return substituted_nibble_2
"""
