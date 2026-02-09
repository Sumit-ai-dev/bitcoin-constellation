import sys
print(f"Python Executable: {sys.executable}")
print(f"Python Path: {sys.path}")
try:
    import bip_utils
    print("Successfully imported bip_utils")
except ImportError as e:
    print(f"Failed to import bip_utils: {e}")
