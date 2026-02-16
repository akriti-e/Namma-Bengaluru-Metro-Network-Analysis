import os
import pandas as pd

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")

EXPECTED = ["Namma_Metro_stations(Bengaluru).csv"]

def verify():
    missing = []
    for fname in EXPECTED:
        p = os.path.join(RAW_DIR, fname)
        if not os.path.exists(p):
            missing.append(fname)
        else:
            try:
                df = pd.read_csv(p)
                print(f"{fname}: exists — {df.shape[0]} rows, {df.shape[1]} cols")
            except Exception as e:
                print(f"{fname}: error reading ({e})")
    if missing:
        print("Missing files:", missing)
    else:
        print("All expected files present.")

if __name__ == "__main__":
    verify()
