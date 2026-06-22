#!/usr/bin/env python3

import sys
import os
import site

if sys.base_prefix == sys.prefix:
    print("MATRIX STATUS: You're still plugged in")

    print(f"\nCurrent Python: {sys.executable}")
    print("Virtual environment: None detected")

    print("\nWARNING: You're in the global environment!")
    print("The machines can see everything you install.")

    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate # On Unix")
    print("matrix_env\\Scripts\\activate # On Window")
    print("\nThen run this program again.")
else:
    print("MATRIX STATUS: Welcome to the construct")

    print(f"\nCurrent Python: {sys.executable}")
    print(f"Virtual environment: {os.path.basename(sys.prefix)}")
    print(f"Environment path: {sys.prefix}")

    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting the global system.")

    print("Package installation path:")
    print(f"{site.getsitepackages()[0]}")
