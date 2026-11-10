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
    binary_plaintext_shift_row_1
)

print("\n--- Step 5: Mix Columns ---")
print("Result:", final_binary_mixcolumns)





# Step 6: Key Scheduling
K1, K2 = Key_Scheduling.key_scheduling(binary_key)

print("\n--- Step 6: Key Scheduling ---")
print("Key Schedule 1:", K1)
print("Key Schedule 2:", K2)


