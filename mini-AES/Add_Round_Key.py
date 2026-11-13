

def add_round_key_0(binary_plaintext, binary_key): 
    """
    Adds the round key to the plaintext in the first round of  mini-AES.
    """

    if len(binary_plaintext) != 16:
        raise ValueError("Plaintext must be exactly 16 bits.")

    if len(binary_key) != 16:
        raise ValueError("Key must be exactly 16 bits.")


    binary_plaintext_k0 = []

    # XOR each bit of the plaintext with the corresponding bit of the key
    for i in range(len(binary_plaintext)):
        binary_plaintext_k0.append(binary_plaintext[i] ^ binary_key[i])
   
    return binary_plaintext_k0
#_________________________________________________________________________________________
#___________________________________________________________________________________________
#___________________________________________________________________________________________


def add_round_key_1(binary_state_mixcolumns, binary_key_1):

    if len(binary_state_mixcolumns) != 16:
        raise ValueError("State must be exactly 16 bits.")

    if len(binary_key_1) != 4 or any(len(word) != 4 for word in binary_key_1):
        raise ValueError("K1 must be a 4x4 matrix.")

    binary_key_1_flat = [
        bit
        for word in binary_key_1
        for bit in word
    ]

    binary_plaintext_k1 = []

    for i in range(16):
        state_bit = int(binary_state_mixcolumns[i])
        key_bit = binary_key_1_flat[i]

        binary_plaintext_k1.append(state_bit ^ key_bit)

    return binary_plaintext_k1








def add_round_key_2(binary_state_shift_row_2, binary_key_2):

    if len(binary_state_shift_row_2) != 16:
        raise ValueError("State must be exactly 16 bits.")

    if len(binary_key_2) != 4 or any(len(word) != 4 for word in binary_key_2):
        raise ValueError("K2 must be a 4x4 matrix.")


    binary_key_2_flat = [
        bit
        for word in binary_key_2
        for bit in word
    ]


    binary_plaintext_k2 = []



    for i in range(16):
        state_bit = int(binary_state_shift_row_2[i])
        key_bit = binary_key_2_flat[i]

        binary_plaintext_k2.append(state_bit ^ key_bit)



    return binary_plaintext_k2

