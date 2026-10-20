
import re


def user_input (plain_text=None, key=None):

    binary_plaintext =[]
    binary_key = []


    plaintext_type=input("Please Choose your Plaintext type - [H] for Hex or [B] for Binary:").strip().upper()
    
    if plaintext_type not in ("H", "B"):
        raise ValueError("Please choose H or B only.")

    if plaintext_type == "H":
        
        print("Plaintext must be exactly 4 Hex digits (0-9, A-F). Example: 6F6B")
        plain_text = input("Please enter your Plaintext in Hexadecimal format:")
        

        plain_text = str(plain_text).replace(" ", "").upper()

        plain_text = re.sub(r"^(?:0X|OX)+", "", plain_text)

        
        
        if not re.fullmatch(r"[0-9A-F]{4}", plain_text):
            raise ValueError(
            "Plaintext must contain exactly 4 hexadecimal digits."
        )

        
        for digit in plain_text:
            binary_digit = format(int(digit, 16),"04b")

            for bit in binary_digit:
                binary_plaintext.append(int(bit))


    elif plaintext_type == "B":
        
        print("Plaintext must be exactly 16 bits (0s and 1s). Example: 0110111101101011")
        plain_text = input("Please enter your Plaintext in Binary format:")
        
        plain_text =plain_text.replace(" ", "")

        if not re.fullmatch(r"[01]{16}", plain_text):
            raise ValueError(
            "Plaintext must contain exactly 16 bits (0s and 1s)."
        )

        binary_plaintext = [int(bit) for bit in plain_text]



    key_type=input("Please Choose your Key type - [H] for Hex or [B] for Binary:").strip().upper()
    
    if key_type not in ("H", "B"):
            raise ValueError("Please choose H or B only.")

    if key_type == "H":
        
        print("Key must be exactly 4 Hex digits (0-9, A-F). Example: 6F6B")
        key = input("Please enter your Key in Hexadecimal format:")
        

        key = str(key).replace(" ", "").upper()

        key = re.sub(r"^(?:0X|OX)+", "", key)

        
        
        if not re.fullmatch(r"[0-9A-F]{4}", key):
            raise ValueError(
            "Key must contain exactly 4 hexadecimal digits."
        )

        
        for digit in key:
            binary_digit = format(int(digit, 16),"04b")

            for bit in binary_digit:
                binary_key.append(int(bit))



    elif key_type == "B":
        
        print("Key must be exactly 16 bits (0s and 1s). Example: 0110111101101011")
        key = input("Please enter your Key in Binary format:")
        
        key =key.replace(" ", "")

        if not re.fullmatch(r"[01]{16}", key):
            raise ValueError(
            "Key must contain exactly 16 bits (0s and 1s)."
        )

        binary_key = [int(bit) for bit in key]

    return binary_plaintext, binary_key
    

