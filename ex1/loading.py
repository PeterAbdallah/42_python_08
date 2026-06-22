#!/usr/bin/env python3

import importlib

modules = {}
DEPENDENCIES = ["numpy", "pandas", "matplotlib"]

for dep in DEPENDENCIES:
    try:
        modules[dep] = importlib.import_module(dep)
    except ImportError:
        modules[dep] = None


def check_dependencies():
    print("Checking dependencies:\n")

    all_ok = True

    for name, module in modules.items():

        if module is None:
            print(f"[MISSING] {name} - install required")
            all_ok = False

        else:
            try:
                version = module.__version__
            except AttributeError:
                version = "unknown"
            print(f"[OK] {name} ({version}) - ready")

    if not all_ok:
        print("\nDependencies missing.\n")

        print("Install with pip:")
        print("  pip install -r requirements.txt\n")

        print("Install with Poetry:")
        print("  poetry install")
        print("  poetry run python loading.py\n")

        exit(1)


if __name__ == "__main__":
    check_dependencies()
    print("Analyzing Matrix data...")

    try:
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
    except ImportError:
        np = pd = plt = None

    if np and pd and plt:
        print("Processing 1000 data points...")
        x = np.arange(1000)
        y = np.random.rand(1000)

        df = pd.DataFrame({
            "index": x,
            "value": y
        })

        print("Generating visualization...\n")
        plt.plot(df["index"], df["value"])
        plt.savefig("matrix_analysis.png")

        print("Analysis complete!")
        print("Results saved to: matrix_analysis.png")
        plt.show()
