import os
import pandas as pd

EXPECTED = ["Namma_Metro_stations(Bengaluru).csv"]

def load_csv(path):
    if os.path.exists(path):
        df = pd.read_csv(path)
        print(f"Loaded {os.path.basename(path)} — {df.shape[0]} rows")
        return df
    print(f"Missing: {os.path.basename(path)}")
    return None

def main(raw_dir="data/raw", processed_dir="data/processed"):
    os.makedirs(processed_dir, exist_ok=True)
    for fname in EXPECTED:
        p = os.path.join(raw_dir, fname)
        df = load_csv(p)
        if df is not None:
            df.columns = [c.strip() for c in df.columns]
            df = df.dropna(axis=1, how="all")
            out = os.path.join(processed_dir, fname)
            df.to_csv(out, index=False)
    print("Ingest finished. Check data/processed for cleaned files.")

if __name__ == "__main__":
    main()
