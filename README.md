# Mini-AES

A Python implementation of the core operations for a 16-bit Mini-AES cipher. The project is organized into small modules for input handling, round-key operations, nibble substitution, row shifting, key scheduling, and column mixing.

## Requirements

- Python 3
- SymPy — used by Mix Columns for GF(2⁴) polynomial arithmetic
- openpyxl — used only by `generate_dataset.py` to write the Excel files
- `re`, `random`, `pathlib` (included with Python)

Install them from the repository root with:

```bash
python -m pip install -r requirements.txt
```

## Run

Open a terminal in the `mini-AES` folder and run:

```bash
python main.py
```

Enter plaintext and key as either:

- **Hexadecimal:** exactly 4 hex digits, such as `6F6B`
- **Binary:** exactly 16 bits, such as `0110111101101011`

The program runs the full two-round Mini-AES encryption and prints every step: the converted input, Add Round Key 0, Nibble Substitution, Shift Rows, Mix Columns, the round keys `K1` and `K2`, Add Round Key 1, the second-round Nibble Substitution and Shift Rows, and the final ciphertext in binary and hexadecimal.

Example: plaintext `6F6B` with key `6F6B` gives ciphertext `0xCF0A`.

## Dataset

`generate_dataset.py` (in the repository root) builds a dataset of 100 Mini-AES encryptions using the project's own modules. Run it from anywhere:

```bash
python generate_dataset.py
```

It creates a `Dataset` folder next to the script with two files:

- `mini_aes_hex.xlsx` — every value in hexadecimal
- `mini_aes_binary.xlsx` — every value in binary

Each row is one encryption: a random 16-bit plaintext and key, `K1`, `K2`, every intermediate state of both rounds, and the ciphertext. The plaintext/key pairs are uniformly random 16-bit values from Python's `random` module with `seed = 2026` (no duplicate pairs), so running the script again always produces the same dataset.

## Cipher operations

- **Add Round Key:** XORs the 16-bit state with the initial key or a generated round key.
- **Nibble Substitution:** applies the 4-bit S-box to each nibble.
- **Shift Rows:** provides first- and second-round row-shift operations.
- **Key Scheduling:** derives round keys `K1` and `K2` from the 16-bit input key.
- **Mix Columns:** multiplies each state column by the matrix `[[3, 2], [2, 3]]` over GF(2⁴) with the irreducible polynomial `x⁴ + x + 1` (applied in round 1 only).

## Project structure

- `generate_dataset.py` — generates the dataset into the `Dataset` folder.
- `mini-AES/`
  - `main.py` — runs the interactive two-round encryption.
  - `User_Input.py` — validates hexadecimal or binary plaintext and key input and converts both to bit lists.
  - `Add_Round_Key.py` — implements the initial key XOR and round-key XOR helpers.
  - `Nibble_Substitution.py` — defines the S-box and substitution functions.
  - `Shift_Row.py` — implements the first- and second-round row shifts.
  - `Key_Scheduling.py` — generates `K1` and `K2`.
  - `Mix_Columns.py` — implements Mix Columns over GF(2⁴) using SymPy.

## Authors & Affiliation

**Mina Wagih Zakaria**, **Amr Alaa Abbas**, **Laila Osama Mohamed**  
*Department of Artificial Intelligence, Faculty of Computer Science, Egyptian Chinese University (ECU), Egypt*

**Academic Supervisor:**  
**Dr. Sara Abdelghafar Ahmed**  
*Assistant Professor of Artificial Intelligence, Egyptian Chinese University (ECU), Egypt*

---

## Acknowledgements
The authors would like to express their appreciation to **Dr. Sara Abdelghafar Ahmed** for her academic guidance, continuous follow-up, and constructive feedback throughout the development and documentation of this work.
