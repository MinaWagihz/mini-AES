"""
Generate the Mini-AES dataset.

Each row is one full Mini-AES encryption: a random 16-bit plaintext and key,
every intermediate state of both rounds, and the final ciphertext.

Output (created next to this script):
    Dataset/mini_aes_hex.xlsx
    Dataset/mini_aes_binary.xlsx

Run from anywhere:
    python generate_dataset.py

Requirements: sympy, openpyxl
"""
import random
import re
import sys
from importlib import import_module
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent

# The project's modules live in the "mini-AES" folder (not a package), so add it to the path.

sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "mini-AES"))
Add_Round_Key = import_module("Add_Round_Key")
Key_Scheduling = import_module("Key_Scheduling")
Mix_Columns = import_module("Mix_Columns")
Nibble_Substitution = import_module("Nibble_Substitution")
Shift_Row = import_module("Shift_Row")

OUTPUT_DIR = ROOT / "Dataset"
N_ROWS = 100
SEED = 2026

# (column name in the file, key in the encryption trace)
STEPS = [
    ("k1", "k1"),
    ("k2", "k2"),
    ("Add_Round_key0", "add_round_key_0"),
    ("r1_Nibble_Sub", "nibble_sub_1"),
    ("r1_Shift_Rows", "shift_rows_1"),
    ("r1_Mix_Columns", "mix_columns"),
    ("r1_Add_Round_key1", "add_round_key_1"),
    ("r2_Nibble_Sub", "nibble_sub_2"),
    ("r2_Shift_Rows", "shift_rows_2"),
]


# ---------------- input  ----------------
def generated_input(plain_text, key):

    binary_plaintext =[]
    binary_key = []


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

    return binary_plaintext, binary_key


# ---------------- output conversions ----------------

def bits_to_binary(bits):
    """List of bits / bit string / list of 4-bit words -> '0101...' string."""
    if bits and isinstance(bits[0], list):
        bits = [bit for word in bits for bit in word]
    return "".join(str(bit) for bit in bits)


def bits_to_hex(bits):
    return format(int(bits_to_binary(bits), 2), "04X")


# ---------------- encryption with the project's modules ----------------
def encrypt(binary_plaintext, binary_key):
    """Run Mini-AES exactly as main.py does and return every intermediate state."""
    add_round_key_0 = Add_Round_Key.add_round_key_0(binary_plaintext, binary_key)
    nibble_sub_1 = Nibble_Substitution.nibble_substitution(add_round_key_0)
    shift_rows_1 = Shift_Row.shift_row_1(nibble_sub_1)
    mix_columns = Mix_Columns.mix_colmns(bits_to_binary(shift_rows_1))

    k1, k2 = Key_Scheduling.key_scheduling(binary_key)

    add_round_key_1 = Add_Round_Key.add_round_key_1(mix_columns, k1)
    nibble_sub_2 = Nibble_Substitution.nibble_substitution_1(add_round_key_1)
    shift_rows_2 = Shift_Row.shift_row_2(nibble_sub_2)
    ciphertext = Add_Round_Key.add_round_key_2(shift_rows_2, k2)

    return {
        "k1": k1,
        "k2": k2,
        "add_round_key_0": add_round_key_0,
        "nibble_sub_1": nibble_sub_1,
        "shift_rows_1": shift_rows_1,
        "mix_columns": mix_columns,
        "add_round_key_1": add_round_key_1,
        "nibble_sub_2": nibble_sub_2,
        "shift_rows_2": shift_rows_2,
        "ciphertext": ciphertext,
    }


# ---------------- random (plaintext, key) pairs ----------------
def generate_pairs(n=N_ROWS, seed=SEED):
    """n unique (plaintext, key) pairs of uniformly random 16-bit values."""
    random.seed(seed)
    seen, pairs = set(), []
    while len(pairs) < n:
        plaintext, key = random.getrandbits(16), random.getrandbits(16)
        if (plaintext, key) in seen:
            continue
        seen.add((plaintext, key))
        pairs.append((plaintext, key))
    return pairs


# ---------------- build and save ----------------
def build_rows(pairs):
    headers = {"hex": ["id", "Plain_Text_hex", "Plain_Text_binary", "Key_hex", "Key_binary"],
               "binary": ["id", "Plain_Text_hex", "Plain_Text_binary", "Key_hex", "Key_binary"]}
    for fmt in headers:
        headers[fmt] += [f"{name}_{fmt}" for name, _ in STEPS]
        headers[fmt] += ["Ciphertext_hex", "Ciphertext_binary"]

    rows = {"hex": [], "binary": []}
    for row_id, (plaintext, key) in enumerate(pairs, start=1):
        p_bits, k_bits = generated_input(format(plaintext, "04X"), format(key, "04X"))
        trace = encrypt(p_bits, k_bits)

        head = [str(row_id), bits_to_hex(p_bits), bits_to_binary(p_bits),
                bits_to_hex(k_bits), bits_to_binary(k_bits)]
        tail = [bits_to_hex(trace["ciphertext"]), bits_to_binary(trace["ciphertext"])]

        rows["hex"].append(head + [bits_to_hex(trace[k]) for _, k in STEPS] + tail)
        rows["binary"].append(head + [bits_to_binary(trace[k]) for _, k in STEPS] + tail)
    return headers, rows


def save_xlsx(path, sheet_name, header, rows):
    wb = Workbook()
    del wb[wb.sheetnames[0]]            # drop the default empty sheet
    ws = wb.create_sheet(sheet_name)
    ws.append(header)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row in rows:
        ws.append(row)
    # store everything as text so Excel keeps leading zeros and doesn't read 1E7E as a number
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.number_format = "@"
    for index, column in enumerate(ws.columns, start=1):
        width = max(len(str(cell.value)) for cell in column) + 2
        ws.column_dimensions[get_column_letter(index)].width = width
    wb.save(path)


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    headers, rows = build_rows(generate_pairs())
    for fmt in ("hex", "binary"):
        path = OUTPUT_DIR / f"mini_aes_{fmt}.xlsx"
        save_xlsx(path, fmt, headers[fmt], rows[fmt])
        print(f"Saved {len(rows[fmt])} rows -> {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
