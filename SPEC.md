# P6 MINI ELF INSPECTOR — IMPLEMENTATION SPECIFICATION

## OBJECTIVE
Build a Python utility that reads an ELF header directly from a binary file and interprets its fields.

This project uses Python to reinforce the binary structure concepts investigated in P5.

**Do not use a third-party ELF parsing library.**

---

## 01. MODULE IMPORTS

Import from Python standard library only:

- `struct` - binary data interpretation
- `sys` - command-line arguments and process exit status

---

## 02. ELF CONSTANT DEFINITIONS

Define the ELF magic byte sequence:

```python
ELF_MAGIC = [0x7f, ord('E'), ord('L'), ord('F')]
```

Define mappings for supported ELF file types:

```python
ELF_TYPES = {
    0: "NONE",
    1: "REL",
    2: "EXEC",
    3: "DYN",
    4: "CORE"
}
```

Define mappings for supported machine architectures:

```python
ELF_MACHINES = {
    0x03: "x86",
    0x28: "ARM",
    0x3E: "x86-64",
    0xB7: "AArch64",
    0xF3: "RISC-V"
}
```

Unknown values must produce a readable fallback description.

---

## 03. FILE INSPECTION FUNCTION

Implement:

```python
def inspect(path):
    """
    Inspect an ELF file header.
    
    Args:
        path: Path to the binary file
        
    Returns:
        0 on success, 1 on failure
    """
```

**IMPLEMENTATION SEQUENCE:**

1. Receive the supplied file path
2. Attempt to open the file in binary read mode
3. Use a try-except block to catch `FileNotFoundError` and `IOError`
4. Display a useful error message when opening fails
5. Return 1 on failure

---

## 04. ELF IDENTIFICATION FIELD

Read the first 16 bytes (ELF identification field):

```python
e_ident = f.read(16)
if len(e_ident) != 16:
    print("Error: file too short")
    return 1
```

**Validate the ELF magic bytes:**

Compare the first 4 bytes with `ELF_MAGIC`.

Reject files that do not contain a valid ELF signature.

---

## 05. ELF CLASS IDENTIFICATION

Extract the ELF class from byte 4 of e_ident:

```python
ei_class = e_ident[4]
```

**Interpret:**
- Value 1: ELF32
- Value 2: ELF64

Reject unsupported class values.

Store the resulting bit width for later processing.

---

## 06. BYTE ORDER IDENTIFICATION

Extract the ELF data encoding value from byte 5:

```python
ei_data = e_ident[5]
```

**Interpret:**
- Value 1: little-endian (use `<` prefix)
- Value 2: big-endian (use `>` prefix)

Determine the corresponding struct format prefix.

Reject unsupported byte-order values.

---

## 07. ELF HEADER FIELD EXTRACTION

The first 16 bytes represent `e_ident`.

The remaining fields investigated in this exercise are:

- `e_type`: 2 bytes (unsigned short)
- `e_machine`: 2 bytes (unsigned short)
- `e_version`: 4 bytes (unsigned int)
- `e_entry`: 4 bytes for ELF32, 8 bytes for ELF64

**Construct the appropriate struct format:**

For ELF64 little-endian:
```python
fmt = "<HHI Q"
```

For ELF32 little-endian:
```python
fmt = "<HHI I"
```

**Remember:**
- `H` = unsigned short (2 bytes)
- `I` = unsigned int (4 bytes)
- `Q` = unsigned long long (8 bytes)
- `<` = little-endian
- `>` = big-endian

---

## 08. BINARY DATA EXTRACTION

**IMPLEMENTATION SEQUENCE:**

1. Calculate the required structure size using `struct.calcsize(fmt)`
2. Read the required number of bytes from the file
3. Confirm that the returned data has the expected length
4. Reject incomplete or truncated headers
5. Unpack the binary fields using `struct.unpack(fmt, data)`
6. Assign the extracted values to meaningful variables

```python
header_size = struct.calcsize(fmt)
header_data = f.read(header_size)

if len(header_data) != header_size:
    print("Error: truncated ELF header")
    return 1

e_type, e_machine, e_version, e_entry = struct.unpack(fmt, header_data)
```

**Do not assume that a read operation always returns the requested number of bytes.**

---

## 09. TYPE AND ARCHITECTURE INTERPRETATION

Look up the extracted ELF type:

```python
type_name = ELF_TYPES.get(e_type, f"UNKNOWN ({e_type})")
```

Look up the extracted machine architecture:

```python
machine_name = ELF_MACHINES.get(e_machine, f"UNKNOWN (0x{e_machine:x})")
```

When a value is not present in the mapping:
- Preserve the numeric value
- Produce an understandable unknown-value description

---

## 10. OUTPUT FORMATTING

Display:

1. ELF class (32-bit or 64-bit)
2. Byte order (little-endian or big-endian)
3. ELF file type
4. Machine architecture
5. Entry point in hexadecimal

**Example output format:**

```
ELF Class:        64-bit
Byte Order:       little-endian
Type:             DYN
Machine:          x86-64
Entry Point:      0x1060
```

**Requirements:**
- Display the entry point in hexadecimal with 0x prefix
- Use readable labels
- Handle unknown values gracefully
- Keep output consistent

---

## 11. MAIN FUNCTION

Implement:

```python
def main():
    """
    Main entry point.
    
    Returns:
        Exit status code
    """
```

**IMPLEMENTATION SEQUENCE:**

1. Check `len(sys.argv)`
2. Require exactly 2 arguments (program name + file path)
3. Display a usage message when arguments are incorrect:
   ```
   Usage: python3 mini_elf_inspector.py <binary-file>
   ```
4. Return status code 2 for incorrect usage
5. Pass `sys.argv[1]` to `inspect()`
6. Return the inspection function's status code

---

## 12. PROGRAM ENTRY POINT

Implement the standard Python module execution check:

```python
if __name__ == "__main__":
    sys.exit(main())
```

**When the script is executed directly:**
- Call `main()`
- Pass its result to `sys.exit()`

**When imported as a module:**
- Do not automatically execute the inspection workflow

---

## 13. TESTING

Test using various file types:

**Valid ELF files:**
```bash
python3 mini_elf_inspector.py /bin/ls
python3 mini_elf_inspector.py /lib/x86_64-linux-gnu/libc.so.6
python3 mini_elf_inspector.py ../p5-elf-lab/build/elf_lab
```

**Invalid files:**
```bash
python3 mini_elf_inspector.py /etc/passwd         # text file
python3 mini_elf_inspector.py /dev/null           # empty file
python3 mini_elf_inspector.py nonexistent.bin     # missing file
```

**Compare with readelf:**
```bash
readelf -h /bin/ls
```

**Check that your output matches:**
- ELF class
- Machine type
- Entry point address
- File type

---

## 14. IMPORTANT LIMITATIONS

This project parses only:
- The ELF identification field (16 bytes)
- Selected ELF header fields (type, machine, version, entry)

**It does not yet parse:**
- Program header entries
- Section header entries
- Symbol tables
- Relocation tables
- Dynamic linking information

**An ELF DYN type alone does not distinguish:**
- A PIE executable from a shared library
- Both are of type DYN

To distinguish them, you would need to inspect program headers for the INTERP segment.

---

## COMPLETE IMPLEMENTATION STRUCTURE

```python
#!/usr/bin/env python3
import struct
import sys

# Constants
ELF_MAGIC = [0x7f, ord('E'), ord('L'), ord('F')]
ELF_TYPES = { ... }
ELF_MACHINES = { ... }

def inspect(path):
    # Open file
    # Read e_ident
    # Validate magic
    # Extract class and byte order
    # Build struct format
    # Read header fields
    # Unpack data
    # Look up values
    # Display results
    return 0

def main():
    # Check arguments
    # Call inspect
    return status

if __name__ == "__main__":
    sys.exit(main())
```

---

## INVESTIGATION QUESTIONS

Document in `notes/p6.md`:

1. What is the entry point of /bin/ls?
2. What machine architecture does it target?
3. Is it a PIE executable or a traditional executable?
4. How does the entry point compare with P5's binary?
5. What happens when you try to inspect a text file?
6. What happens with a truncated ELF file?
7. Why do we need to know the ELF class before reading the full header?
8. Why do we need to know the byte order?
