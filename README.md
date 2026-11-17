# Mini-AES

A Python implementation of the core operations for a 16-bit Mini-AES cipher. The project is organized into small modules for input handling, round-key operations, nibble substitution, row shifting, key scheduling, and column mixing.

## Requirements

- Python 3
- SymPy
- `re` (included with Python)

Install SymPy with:

```bash
python -m pip install sympy
```

## Run

Open a terminal in the `mini-AES` folder and run:

```bash
python main.py
```

Enter plaintext and key as either:

- **Hexadecimal:** exactly 4 hex digits, such as `6F6B`
- **Binary:** exactly 16 bits, such as `0110111101101011`

The program prints the converted input, the initial Add Round Key result, the nibble-substituted state, the row-shifted state, and the two round keys generated from the key schedule.

## Cipher operations

- **Add Round Key:** XORs the 16-bit state with the initial key or a generated round key.
- **Nibble Substitution:** applies the 4-bit S-box to each nibble.
- **Shift Rows:** provides first- and second-round row-shift operations.
- **Key Scheduling:** derives round keys `K1` and `K2` from the 16-bit input key.
- **Mix Columns:** `Mix_Columns.py` contains the column-mixing setup.

## Project structure

- `main.py` — runs the current interactive demonstration.
- `User_Input.py` — validates hexadecimal or binary plaintext and key input and converts both to bit lists.
- `Add_Round_Key.py` — implements the initial key XOR and round-key XOR helpers.
- `Nibble_Substitution.py` — defines the S-box and substitution functions.
- `Shift_Row.py` — implements the first- and second-round row shifts.
- `Key_Scheduling.py` — generates `K1` and `K2`.
- `Mix_Columns.py` — contains the column-mixing function scaffold.

The `re` module used for input validation is part of Python and does not need a separate installation. The operation modules can be used individually. The current `main.py` demonstrates the input, initial key addition, substitution, first row shift, and key schedule; it does not yet call every operation module as a complete end-to-end encryption flow.

This is a small educational cipher project and is not intended for protecting real data. The `.venv` directory is a local Python environment and is not required to run the project elsewhere.
