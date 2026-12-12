#!/usr/bin/env python3
# P6 MINI ELF INSPECTOR
# Objective: Read and parse ELF headers directly (no libraries except struct and sys)

# Import struct for binary data parsing

# Import sys for command-line arguments and exit codes


# Define the ELF magic bytes (first 4 bytes of any ELF file)
# ELF_MAGIC = [0x7f, ord('E'), ord('L'), ord('F')]


# Define a dictionary mapping ELF type numbers to names
# ELF_TYPES = {0: "NONE", 1: "REL", 2: "EXEC", 3: "DYN", 4: "CORE"}


# Define a dictionary mapping machine architecture numbers to names
# ELF_MACHINES = {0x03: "x86", 0x28: "ARM", 0x3E: "x86-64", 0xB7: "AArch64", 0xF3: "RISC-V"}


# ============================================================
# FUNCTION: inspect
# Parameters: path (string - path to binary file)
# Return: 0 on success, 1 on failure
# ============================================================

# Define function inspect(path):

    # Try to open the file (use try/except for error handling)
    # Open the file in binary read mode: open(path, 'rb')
    
        # Read the first 16 bytes (the ELF identification field)
        # e_ident = f.read(16)
        
        
        # Check if we got exactly 16 bytes
        # If len(e_ident) != 16, print error and return 1
        
        
        # Validate the magic bytes (first 4 bytes)
        # Compare e_ident[0:4] with ELF_MAGIC
        # If they don't match, print "Not an ELF file" and return 1
        
        
        # Extract the ELF class (5th byte, index 4)
        # ei_class = e_ident[4]
        # If ei_class == 1: it's 32-bit
        # If ei_class == 2: it's 64-bit
        # Otherwise: unsupported, return 1
        
        
        # Extract the byte order (6th byte, index 5)
        # ei_data = e_ident[5]
        # If ei_data == 1: little-endian (use '<' in struct format)
        # If ei_data == 2: big-endian (use '>' in struct format)
        # Otherwise: unsupported, return 1
        
        
        # Build the struct format string for the header fields
        # Format: endian_prefix + "HHI" + entry_size
        # H = unsigned short (2 bytes) for e_type
        # H = unsigned short (2 bytes) for e_machine
        # I = unsigned int (4 bytes) for e_version
        # Q = unsigned long long (8 bytes) for e_entry if 64-bit
        # I = unsigned int (4 bytes) for e_entry if 32-bit
        
        
        # Calculate the size of the structure
        # header_size = struct.calcsize(fmt)
        
        
        # Read that many bytes from the file
        # header_data = f.read(header_size)
        
        
        # Check if we got the expected number of bytes
        # If len(header_data) != header_size, print "Truncated header" and return 1
        
        
        # Unpack the binary data into variables
        # e_type, e_machine, e_version, e_entry = struct.unpack(fmt, header_data)
        
        
        # Look up the type name in ELF_TYPES dictionary
        # Use .get() with a fallback for unknown values
        # type_name = ELF_TYPES.get(e_type, f"UNKNOWN ({e_type})")
        
        
        # Look up the machine name in ELF_MACHINES dictionary
        # machine_name = ELF_MACHINES.get(e_machine, f"UNKNOWN (0x{e_machine:x})")
        
        
        # Print the results:
        # Print ELF class (32-bit or 64-bit)
        
        
        # Print byte order (little-endian or big-endian)
        
        
        # Print ELF type
        
        
        # Print machine architecture
        
        
        # Print entry point in hex format: f"0x{e_entry:x}"
        
        
        # Return 0 (success)
        
    
    # Except block for FileNotFoundError
    # Print error message and return 1
    
    
    # Except block for IOError
    # Print error message and return 1
    


# ============================================================
# FUNCTION: main
# Parameters: none
# Return: exit status code
# ============================================================

# Define function main():

    # Check if we have exactly 2 arguments (program name + file path)
    # if len(sys.argv) != 2:
    
        # Print usage message: "Usage: python3 mini_elf_inspector.py <binary-file>"
        
        # Return 2 (incorrect usage)
        
    
    # Get the file path from sys.argv[1]
    
    
    # Call inspect() with the file path and return its result
    


# ============================================================
# MODULE ENTRY POINT
# ============================================================

# If this script is being run directly (not imported)
# if __name__ == "__main__":

    # Call main() and pass its return value to sys.exit()
    


# TESTING:
# python3 mini_elf_inspector.py /bin/ls
# python3 mini_elf_inspector.py ../p5-elf-lab/build/elf_lab
# python3 mini_elf_inspector.py /etc/passwd  (should fail - not ELF)
#
# COMPARE WITH:
# readelf -h /bin/ls
# (Your output should match the Class, Machine, and Entry point)
