import User_Input,Add_Round_Key,Nibble_Substitution,Shift_Row,Mix_Columns,Key_Scheduling

# Step 1: Get plaintext and key
binary_plaintext, binary_key = User_Input.user_input()

print("\n--- Step 1: User Input ---")
print("Binary Plaintext:", binary_plaintext)
print("Binary Key:", binary_key)



# Step 2: Add Round Key 0
binary_plaintext_k0 = Add_Round_Key.add_round_key_0(
    binary_plaintext,
    binary_key
)

print("\n--- Step 2: Add Round Key 0 ---")
print("Result:", binary_plaintext_k0)


# Step 3: Nibble Substitution
binary_plaintext_substitution_1 = Nibble_Substitution.nibble_substitution(
    binary_plaintext_k0
)

print("\n--- Step 3: Nibble Substitution ---")
print("Result:", "".join(map(str, binary_plaintext_substitution_1)))


# Step 4: Shift Rows
binary_plaintext_shift_row_1 = Shift_Row.shift_row_1(
    binary_plaintext_substitution_1
)

print("\n--- Step 4: Shift Rows ---")
print("Result:", "".join(map(str, binary_plaintext_shift_row_1)))



# Step 5: Mix Columns
final_binary_mixcolumns = Mix_Columns.mix_colmns(
    "".join(map(str, binary_plaintext_shift_row_1))
)

print("\n--- Step 5: Mix Columns ---")
print("Result:", final_binary_mixcolumns)




# Step 6: Key Scheduling
K1, K2 = Key_Scheduling.key_scheduling(binary_key)

print("\n--- Step 6: Key Scheduling ---")
print("Key Schedule 1:", K1)
print("Key Schedule 2:", K2)



# Step 7: Add Round Key 1
binary_plaintext_k1 = Add_Round_Key.add_round_key_1(
    final_binary_mixcolumns,
    K1
)

print("\n--- Step 7: Add Round Key 1 ---")
print("Result:", "".join(map(str, binary_plaintext_k1)))



# Step 8: Nibble Substitution (Round 2)
binary_plaintext_substitution_2 = Nibble_Substitution.nibble_substitution_1(
    binary_plaintext_k1
)

print("\n--- Step 8: Nibble Substitution (Round 2) ---")
print("Result:", "".join(map(str, binary_plaintext_substitution_2)))



# Step 9: Shift Rows (Round 2)
binary_plaintext_shift_row_2 = Shift_Row.shift_row_2(
    binary_plaintext_substitution_2
)

print("\n--- Step 9: Shift Rows (Round 2) ---")
print("Result:", "".join(map(str, binary_plaintext_shift_row_2)))



# Step 10: Add Round Key 2
binary_plaintext_k2 = Add_Round_Key.add_round_key_2(
    binary_plaintext_shift_row_2,
    K2
)

print("\n--- Step 10: Add Round Key 2 ---")
print("Final Ciphertext:", "".join(map(str, binary_plaintext_k2)))

## Convert binary ciphertext to hexadecimal 
Hex_Cipher_text = "0x" + format(int("".join(map(str, binary_plaintext_k2)), 2), '04X')
print("Hex Cipher text:", Hex_Cipher_text)