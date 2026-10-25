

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

""" 
   def add_round_key_1(binary_state, K1):

        if len(binary_state) != 16:
            raise ValueError("State must be exactly 16 bits.")

        if len(K1) != 16:
            raise ValueError("K1 must contain exactly 16 bits.")

        binary_plaintext_k1 = []

        for i in range(len(binary_state)):
            binary_plaintext_k1.append(binary_state[i] ^ K1[i])

        return binary_plaintext_k1 
 """

