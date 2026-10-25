
def mix_colmns(shifted_binary_plaintext):

    constant_matrix =  [
        ["0011", "0010"],
        ["0010", "0011"]
    ]


    if len(shifted_binary_plaintext) != 16:
        raise ValueError("Input must contain exactly 16 bits.")

    nibbles = [
        shifted_binary_plaintext[i:i+4]
        for i in range(0, 16, 4)
    ]

    shiftrow_matrix = [
        [nibbles[0], nibbles[2]],
        [nibbles[1], nibbles[3]]
    ]





            
    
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