from pyparsing import Each


def shift_row_1(binary_plaintext_substitution_1):
    """
    Applies Shift Rows to the 2x2 Mini-AES state.
    Each nibble contains 4 bits.
    """

    if len(binary_plaintext_substitution_1) != 16:
        raise ValueError("Input must be exactly 16 bits.")

    if any(bit not in (0, 1) for bit in binary_plaintext_substitution_1):
        raise ValueError("Input must contain only 0 and 1.")

    # Split the input into 4 nibbles
    n0 = binary_plaintext_substitution_1[0:4]
    n1 = binary_plaintext_substitution_1[4:8]
    n2 = binary_plaintext_substitution_1[8:12]
    n3 = binary_plaintext_substitution_1[12:16]

    state_matrix = [
    [n0, n2],
    [n3, n1]
    ]

    shifted_binary_plaintext = (
        state_matrix[0][0]
        + state_matrix[1][0]
        + state_matrix[0][1]
        + state_matrix[1][1]
    )

    return shifted_binary_plaintext
    
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
# ---------------------------- Shift Row-2 ----------------------------------------------
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

"""

def shift_row_2(binary_plaintext_substitution_2):


    if len(binary_plaintext_substitution_2) != 16:
        raise ValueError("Input must be exactly 16 bits.")

    if any(bit not in (0, 1) for bit in binary_plaintext_substitution_2):
        raise ValueError("Input must contain only 0 and 1.")

    # Split the input into 4 nibbles
    n0 = binary_plaintext_substitution_2[0:4]
    n1 = binary_plaintext_substitution_2[4:8]
    n2 = binary_plaintext_substitution_2[8:12]
    n3 = binary_plaintext_substitution_2[12:16]

    state_matrix = [
        [n0, n2],
        [n3, n1]
    ]

    shifted_binary_plaintext_2 = (
        state_matrix[0][0]
        + state_matrix[1][0]
        + state_matrix[0][1]
        + state_matrix[1][1]
    )

    return shifted_binary_plaintext_2

"""