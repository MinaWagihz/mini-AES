
import sympy as sp
x = sp.Symbol('x')


def mix_colmns(shifted_binary_plaintext):

     # Step 1: Validate input
    if len(shifted_binary_plaintext) != 16:
        raise ValueError("Input must contain exactly 16 bits.")


    # Step 2: Split into nibbles
    nibbles = [
        shifted_binary_plaintext[i:i+4]
        for i in range(0, 16, 4)
    ]


    # Step 3: Build nibbles Matrix
    nibbles_matrix = [
        [nibbles[0], nibbles[2]],
        [nibbles[1], nibbles[3]]
    ]

    # Step 4: Constant Matrix
    constant_matrix =  [
        ["0011", "0010"],
        ["0010", "0011"]
    ]
    




            
    # Step 5: Polynomial Dictionary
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

    # Step 6: Convert Binary Matrix to Polynomial Matrix
    nibbles_polynomial_matrix = []

    
    for row in nibbles_matrix:
        new_row = []

        for element in row:

            for polynomial, binary in polynomials.items():

                if element == binary:
                    new_row.append(polynomial)

        nibbles_polynomial_matrix.append(new_row)


    
    
    # Step 7: Convert Constant Matrix to Polynomial Matrix
    constant_polynomial_matrix = []

    for row in constant_matrix:
        new_row = []

        for element in row:
            for polynomial, binary in polynomials.items():

                if element == binary:
                    new_row.append(polynomial)
                    break

        constant_polynomial_matrix.append(new_row)





    temporary_multiple_polynomial_matrix = []

    for j in range(2):

        new_row = []

        for i in range(2):

            multiplication_terms = []

            for k in range(2):

                nibble_element = nibbles_polynomial_matrix[k][j]
                constant_element = constant_polynomial_matrix[i][k]

                multiplication_terms.append(
                    (nibble_element, constant_element)
                )

            new_row.append(multiplication_terms)

        temporary_multiple_polynomial_matrix.append(new_row)


    

    temporary_multiple_polynomial_matrix_1 = []

    for column in temporary_multiple_polynomial_matrix:

        new_column = []

        for cell in column:

            multiplication_results = []

            for nibble_element, constant_element in cell:

                first_poly = sp.sympify(nibble_element.replace("^", "**"))
                second_poly = sp.sympify(constant_element.replace("^", "**"))

                result = sp.expand(first_poly * second_poly)

                multiplication_results.append(result)

            new_column.append(multiplication_results)

        temporary_multiple_polynomial_matrix_1.append(new_column)


    temporary_multiple_polynomial_matrix_2 = []

    for column in temporary_multiple_polynomial_matrix_1:

        new_column = []

        for cell in column:

            reduced_polynomials = []

            for result in cell:

                reduced_poly = sp.Poly(result, x, modulus=2)

                reduced_polynomials.append(reduced_poly.as_expr())

            new_column.append(reduced_polynomials)

        temporary_multiple_polynomial_matrix_2.append(new_column)


    # Step 10: Polynomial Reduction

    irreducible_polynomial = sp.Poly( x**4 + x + 1, x, modulus=2)

    temporary_multiple_polynomial_matrix_3 = []

    for column in temporary_multiple_polynomial_matrix_2:

        new_column = []

        for cell in column:

            reduced_polynomials = []

            for result in cell:

                reduced_poly = sp.rem(
                    result,
                    irreducible_polynomial.as_expr(),
                    domain=sp.GF(2)
                )

                reduced_polynomials.append(reduced_poly)

            new_column.append(reduced_polynomials)

        temporary_multiple_polynomial_matrix_3.append(new_column)

    
    # Step 11: Binary Conversion
    temporary_multiple_binary_matrix = []

    for column in temporary_multiple_polynomial_matrix_3:

        new_column = []

        for cell in column:

            binary_results = []

            for result in cell:

                polynomial_string = str(result).replace("**", "^")

                binary_value = polynomials[polynomial_string]

                binary_results.append(binary_value)

            new_column.append(binary_results)

        temporary_multiple_binary_matrix.append(new_column)


    # Step 12: XOR Binary Results

    final_binary_matrix = []

    for row in temporary_multiple_binary_matrix:

        new_row = []

        for cell in row:

            xor_result = int(cell[0], 2) ^ int(cell[1], 2)

            binary_result = format(xor_result, '04b')

            new_row.append(binary_result)

        final_binary_matrix.append(new_row)




    # Display Results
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

    final_binary_mixcolumn = ''.join(
        bit
        for row in final_binary_matrix
        for bit in row
    )

    return final_binary_mixcolumn



# Testing the function separately (without main)

#result = mix_colmns("1110010011101110")
#print(result)

#Final Binary Matrix (XOR):

#1001001111101110

#['1001', '0011']
#['1110', '1110']





