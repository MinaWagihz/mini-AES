# ==============================================================================
# Mini-AES Implementation: MixColumns Transformation
# ==============================================================================
# Mathematical Background & Overview:
# ------------------------------------
# In Mini-AES (a educational, simplified version of the standard AES cipher),
# the MixColumns step provides diffusion across the state matrix.
#
# 1. State Matrix:
#    The 16-bit data block is partitioned into four 4-bit nibbles (S0, S1, S2, S3)
#    and arranged in column-major order in a 2x2 matrix:
#        | S0  S2 |
#        | S1  S3 |
#
# 2. Galois Field Arithmetic (GF(2^4)):
#    Each 4-bit nibble represents an element in the finite field GF(2^4),
#    defined by the irreducible polynomial:
#        P(x) = x^4 + x + 1
#    Each nibble (b3, b2, b1, b0) corresponds to the polynomial:
#        b3*x^3 + b2*x^2 + b1*x + b0
#
# 3. Matrix Multiplication:
#    MixColumns performs matrix multiplication over GF(2^4) between a fixed
#    MDS constant matrix C and the state matrix S:
#        | C00  C01 |   | S0  S2 |   | S0'  S2' |
#        | C10  C11 | * | S1  S3 | = | S1'  S3' |
#
#    Constant Matrix in Mini-AES:
#        | 3  2 |   in binary: | 0011  0010 |   in polynomials: | x+1    x  |
#        | 2  3 |              | 0010  0011 |                   |  x    x+1 |
#
#    Each new cell is computed as:
#        S0' = (C00 * S0) + (C01 * S1)  over GF(2^4)
#        S1' = (C10 * S0) + (C11 * S1)  over GF(2^4)
#        S2' = (C00 * S2) + (C01 * S3)  over GF(2^4)
#        S3' = (C10 * S2) + (C11 * S3)  over GF(2^4)
#
#    Multiplication (*) is polynomial multiplication modulo (x^4 + x + 1) with
#    coefficients in GF(2) (mod 2).
#    Addition (+) in GF(2^4) corresponds to bitwise XOR.
# ==============================================================================

# Import SymPy library for symbolic polynomial manipulation and algebraic operations
import sympy as sp 

# Define 'x' as an algebraic symbol representing the indeterminate in GF(2^4) polynomials
x = sp.Symbol('x')


def mix_colmns(shifted_binary_plaintext):
    """
    Performs the MixColumns transformation on a 16-bit binary string for Mini-AES.

    Parameters:
        shifted_binary_plaintext (str): A 16-bit binary string (result of ShiftRows step).

    Returns:
        str: A 16-bit binary string resulting from matrix multiplication over GF(2^4).

    Raises:
        ValueError: If the input string is not exactly 16 bits long.
    """

    # --------------------------------------------------------------------------
    # Step 1: Validate input
    # --------------------------------------------------------------------------
    # Verify that the input binary string contains exactly 16 bits (4 nibbles).
    # If the length is invalid, raise a ValueError to prevent corrupted matrix processing.
    if len(shifted_binary_plaintext) != 16:
        raise ValueError("Input must contain exactly 16 bits.")


    # --------------------------------------------------------------------------
    # Step 2: Split into nibbles
    # --------------------------------------------------------------------------
    # Break the 16-bit stream into four 4-bit nibbles using list comprehension.
    # nibbles[0]: bits  0-3  (first nibble)
    # nibbles[1]: bits  4-7  (second nibble)
    # nibbles[2]: bits  8-11 (third nibble)
    # nibbles[3]: bits 12-15 (fourth nibble)
    nibbles = [
        shifted_binary_plaintext[i:i+4]
        for i in range(0, 16, 4)
    ]


    # --------------------------------------------------------------------------
    # Step 3: Build nibbles Matrix
    # --------------------------------------------------------------------------
    # Construct the 2x2 state matrix from the 4 nibbles in column-major order:
    # Row 0: [nibbles[0], nibbles[2]]  -> State elements S0, S2
    # Row 1: [nibbles[1], nibbles[3]]  -> State elements S1, S3
    #
    # Matrix representation:
    # | S0  S2 | = | nibbles[0]  nibbles[2] |
    # | S1  S3 |   | nibbles[1]  nibbles[3] |
    nibbles_matrix = [
        [nibbles[0], nibbles[2]],
        [nibbles[1], nibbles[3]]
    ]

    # --------------------------------------------------------------------------
    # Step 4: Constant Matrix
    # --------------------------------------------------------------------------
    # The standard constant matrix for MixColumns in Mini-AES:
    # | 3  2 | in hexadecimal/decimal
    # | 2  3 |
    # Represented in 4-bit binary strings:
    # "0011" = 3 (polynomial: x + 1)
    # "0010" = 2 (polynomial: x)
    constant_matrix =  [
        ["0011", "0010"],
        ["0010", "0011"]
    ]
    




            
    # --------------------------------------------------------------------------
    # Step 5: Polynomial Dictionary
    # --------------------------------------------------------------------------
    # Complete lookup table mapping polynomial representations to 4-bit binary values in GF(2^4).
    # Each bit (b3, b2, b1, b0) represents the coefficient of x^3, x^2, x^1, x^0:
    # e.g., "x^3 + x + 1" has coefficients [1, 0, 1, 1] -> binary "1011".
    polynomials = {
    "0": "0000",
    "1": "0001",
    "x": "0010",
    "x + 1": "0011",
    "x^2": "0100",
    "x^2 + 1": "0101",
    "x^2 + x": "0110",
    "x^2 + x + 1": "0111",
    "x^3": "1000",
    "x^3 + 1": "1001",
    "x^3 + x": "1010",
    "x^3 + x + 1": "1011",
    "x^3 + x^2": "1100",
    "x^3 + x^2 + 1": "1101",
    "x^3 + x^2 + x": "1110",
    "x^3 + x^2 + x + 1": "1111"
    }





    # --------------------------------------------------------------------------
    # Step 6: Convert Binary Matrix to Polynomial Matrix
    # --------------------------------------------------------------------------
    # Map each 4-bit binary nibble in nibbles_matrix to its corresponding
    # symbolic polynomial representation string using the polynomials dictionary.
    nibbles_polynomial_matrix = []

    
    for row in nibbles_matrix:
        new_row = []

        for element in row:

            # Search the dictionary to match the binary value with its polynomial key
            for polynomial, binary in polynomials.items():

                if element == binary:
                    new_row.append(polynomial)

        nibbles_polynomial_matrix.append(new_row)


    





    # --------------------------------------------------------------------------
    # Step 7: Convert Constant Matrix to Polynomial Matrix
    # --------------------------------------------------------------------------
    # Map the constant matrix from binary strings to polynomial representation strings.
    # Resulting matrix:
    # [["x + 1", "x"],
    #  ["x", "x + 1"]]
    constant_polynomial_matrix = []

    for row in constant_matrix:
        new_row = []

        for element in row:
            for polynomial, binary in polynomials.items():

                if element == binary:
                    new_row.append(polynomial)
                    break

        constant_polynomial_matrix.append(new_row)





    # --------------------------------------------------------------------------
    # Step 8: Formulate Multiplication Pairs for Matrix Multiplication
    # --------------------------------------------------------------------------
    # Standard matrix multiplication: Result[:, j] = Constant_Matrix * State[:, j]
    # For column j (j in 0, 1) and row i (i in 0, 1):
    #   Entry (i, j) is the sum over k of: constant_matrix[i][k] * state_matrix[k][j]
    #
    # Here, loops are organized:
    #   for j in range(2):    -> iterate through columns of the state matrix
    #     for i in range(2):  -> iterate through rows of the constant matrix
    #       for k in range(2):-> iterate through terms to multiply (k=0 and k=1)
    #
    # Each cell stores a list of 2 tuples: [(nibble_elem_0, const_elem_0), (nibble_elem_1, const_elem_1)]
    temporary_multiple_polynomial_matrix = []

    for j in range(2):

        new_row = []

        for i in range(2):

            multiplication_terms = []

            for k in range(2):

                # Extract the element from state matrix at row k, column j
                nibble_element = nibbles_polynomial_matrix[k][j]
                # Extract the element from constant matrix at row i, column k
                constant_element = constant_polynomial_matrix[i][k]

                # Store the pair (nibble_element, constant_element) to be multiplied
                multiplication_terms.append(
                    (nibble_element, constant_element)
                )

            new_row.append(multiplication_terms)

        temporary_multiple_polynomial_matrix.append(new_row)


    

    # --------------------------------------------------------------------------
    # Step 9 (Part 1): Symbolic Polynomial Multiplication
    # --------------------------------------------------------------------------
    # Convert polynomial strings to SymPy symbolic expressions using sp.sympify().
    # Replace '^' with '**' for Python power syntax compatibility.
    # Expand the product of (first_poly * second_poly) using algebraic expansion: sp.expand().
    temporary_multiple_polynomial_matrix_1 = []

    for column in temporary_multiple_polynomial_matrix:

        new_column = []

        for cell in column:

            multiplication_results = []

            for nibble_element, constant_element in cell:

                # Parse the strings into SymPy algebraic expressions
                first_poly = sp.sympify(nibble_element.replace("^", "**"))
                second_poly = sp.sympify(constant_element.replace("^", "**"))

                # Perform symbolic polynomial multiplication and expand terms
                result = sp.expand(first_poly * second_poly)

                multiplication_results.append(result)

            new_column.append(multiplication_results)

        temporary_multiple_polynomial_matrix_1.append(new_column)


    # --------------------------------------------------------------------------
    # Step 9 (Part 2): Coefficient Reduction Modulo 2 (GF(2) Arithmetic)
    # --------------------------------------------------------------------------
    # In GF(2^4), polynomial coefficients belong to GF(2) = {0, 1}.
    # Any even coefficient becomes 0 (e.g., 2*x^2 = 0), and odd coefficient becomes 1.
    # sp.Poly(result, x, modulus=2) reduces all polynomial coefficients modulo 2.
    temporary_multiple_polynomial_matrix_2 = []

    for column in temporary_multiple_polynomial_matrix_1:

        new_column = []

        for cell in column:

            reduced_polynomials = []

            for result in cell:

                # Reduce polynomial coefficients modulo 2
                reduced_poly = sp.Poly(result, x, modulus=2)

                # Convert the Poly object back to a standard algebraic expression
                reduced_polynomials.append(reduced_poly.as_expr())

            new_column.append(reduced_polynomials)

        temporary_multiple_polynomial_matrix_2.append(new_column)


    # --------------------------------------------------------------------------
    # Step 10: Polynomial Modular Reduction by Irreducible Polynomial
    # --------------------------------------------------------------------------
    # In GF(2^4), elements must have degree < 4 (degrees 0, 1, 2, 3).
    # If polynomial degree >= 4, it must be reduced modulo the irreducible polynomial:
    #     P(x) = x^4 + x + 1
    # sp.rem(result, irreducible_polynomial, domain=sp.GF(2)) computes the remainder
    # of the polynomial division over the Galois Field GF(2).

    irreducible_polynomial = sp.Poly( x**4 + x + 1, x, modulus=2)  # type: ignore

    temporary_multiple_polynomial_matrix_3 = []

    for column in temporary_multiple_polynomial_matrix_2:

        new_column = []

        for cell in column:

            reduced_polynomials = []

            for result in cell:

                # Compute remainder of polynomial division by (x^4 + x + 1) in GF(2)
                reduced_poly = sp.rem(
                    result,
                    irreducible_polynomial.as_expr(),
                    domain=sp.GF(2)
                )

                reduced_polynomials.append(reduced_poly)

            new_column.append(reduced_polynomials)

        temporary_multiple_polynomial_matrix_3.append(new_column)

    
    # --------------------------------------------------------------------------
    # Step 11: Binary Conversion
    # --------------------------------------------------------------------------
    # Convert the reduced SymPy polynomials back to their 4-bit binary representation.
    # Convert expression to string, replace '**' back with '^', and look up in dictionary.
    temporary_multiple_binary_matrix = []

    for column in temporary_multiple_polynomial_matrix_3:

        new_column = []

        for cell in column:

            binary_results = []

            for result in cell:

                # Format polynomial back to match the keys in the polynomials dictionary
                polynomial_string = str(result).replace("**", "^")

                # Retrieve the corresponding 4-bit binary representation
                binary_value = polynomials[polynomial_string]

                binary_results.append(binary_value)

            new_column.append(binary_results)

        temporary_multiple_binary_matrix.append(new_column)


    # --------------------------------------------------------------------------
    # Step 12: XOR Binary Results (GF(2^4) Addition)
    # --------------------------------------------------------------------------
    # In GF(2^4), addition of two elements is equivalent to bitwise XOR.
    # For each cell, we take the two multiplied terms (cell[0] and cell[1]),
    # convert them from binary base-2 strings to integers, XOR them (^),
    # and format the result back into a 4-bit binary string ('04b').
    final_binary_matrix = []

    for row in temporary_multiple_binary_matrix:

        new_row = []

        for cell in row:

            # Perform bitwise XOR between the two products: term1 XOR term2
            xor_result = int(cell[0], 2) ^ int(cell[1], 2)

            # Format integer result as a 4-bit binary string with leading zeros
            binary_result = format(xor_result, '04b')

            new_row.append(binary_result)

        final_binary_matrix.append(new_row)




    # --------------------------------------------------------------------------
    # Display Results (Optional Debug / Trace Output)
    # --------------------------------------------------------------------------
    # The following print statements can be uncommented to trace each transformation
    # stage step-by-step for educational or verification purposes.
    # print("========== MIX COLUMNS OUTPUT ==========")

    # print("\nOriginal Binary:")
    # print(shifted_binary_plaintext)

    # print("\nNibbles:")
    # print(nibbles)

    # print("\nNibbles Matrix:")
    # for row in nibbles_matrix:
    #     print(row)

    # print("\nConstant Matrix:")
    # for row in constant_matrix:
    #     print(row)

    # print("\nNibbles_Polynomial Matrix:")
    # for row in nibbles_polynomial_matrix:
    #     print(row)

    # print("\nConstant Polynomial Matrix:")
    # for row in constant_polynomial_matrix:
    #     print(row)

    # print("\nTemporary Multiple Polynomial Matrix:")

    # for row in temporary_multiple_polynomial_matrix:
    #     print(row)


    # print("\nTemporary Multiple Polynomial Matrix 1:")

    # for column in temporary_multiple_polynomial_matrix_1:
    #     print(column)

    # print("\nTemporary Multiple Polynomial Matrix 2 (Coefficient Reduction):")

    # for column in temporary_multiple_polynomial_matrix_2:
    #     print(column)

    # print("\nTemporary Multiple Polynomial Matrix 3 (Polynomial Reduction):")

    # for column in temporary_multiple_polynomial_matrix_3:
    #     print(column)

    # print("\nTemporary Multiple Binary Matrix:")

    # for column in temporary_multiple_binary_matrix:
    #     print(column)

    # print("\nFinal Binary Matrix (XOR):")

    # for row in final_binary_matrix:
    #     print(row)

    # --------------------------------------------------------------------------
    # Step 13: Flatten Matrix to 16-bit Binary Output
    # --------------------------------------------------------------------------
    # Concatenate all 4-bit nibbles from the final matrix into a single 16-bit string.
    final_binary_mixcolumn = ''.join(
        bit
        for row in final_binary_matrix
        for bit in row
    )

    # Return the 16-bit binary ciphertext string after MixColumns
    return final_binary_mixcolumn



# ==============================================================================
# Standalone Testing Section
# ==============================================================================
# Testing the function separately (without running main.py).
# Example test input and expected intermediate / final outputs:

# result = mix_colmns("1110010011101110")
# print(result)

# Final Binary Matrix (XOR):
# 1001001111101110

# ['1001', '0011']
# ['1110', '1110']
