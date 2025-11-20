import pandas as pd
import glob
import os

dfs = []

# Load files inside data_raw
for file in glob.glob("data_raw/**/*.csv", recursive=True):
    print("Loading:", file)
    try:
        df = pd.read_csv(file, encoding="latin1", on_bad_lines="skip")
        dfs.append(df)
    except Exception as e:
        print("❌ Error:", file, e)

merged = pd.concat(dfs, ignore_index=True)
merged.to_csv("merged_raw.csv", index=False)
print("\n✔ merged_raw.csv created!")
print("Total rows:", len(merged))
