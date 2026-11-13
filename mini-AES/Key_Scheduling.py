
import Nibble_Substitution

def key_scheduling(binary_key):

    if len(binary_key) != 16:
        raise ValueError("Key must contain exactly 16 bits.")
    #Divide the 16-bit input key into four 4-bit nibbles w_0, w_1, w_2, w_3
    w0 = binary_key[0:4]
    w1 = binary_key[4:8]
    w2 = binary_key[8:12]
    w3 = binary_key[12:16]

    constant_1 = [0, 0, 0, 1]
    constant_2 = [0, 0, 1, 0]



    substitution_w3 = Nibble_Substitution.single_nibble_substitution(w3)

    #Generate K1 (w4..w7) and K2 (w8..w11) iteratively

    w4 = [w0[i] ^ substitution_w3[i] for i in range(4)]
    w4 = [w4[i] ^ constant_1[i] for i in range(4)]

    w5 = [w1[i] ^ w4[i] for i in range(4)]

    w6 = [w2[i] ^ w5[i] for i in range(4)]

    w7 = [w3[i] ^ w6[i] for i in range(4)]

    substitution_w7 = Nibble_Substitution.single_nibble_substitution(w7)

    w8 = [w4[i] ^ substitution_w7[i] for i in range(4)]
    w8 = [w8[i] ^ constant_2[i] for i in range(4)]

    w9 = [w5[i] ^ w8[i] for i in range(4)]

    w10 = [w6[i] ^ w9[i] for i in range(4)]

    w11 = [w7[i] ^ w10[i] for i in range(4)]



    K1 = [w4, w5, w6, w7]
    K2 = [w8, w9, w10, w11]
    
    return K1, K2
