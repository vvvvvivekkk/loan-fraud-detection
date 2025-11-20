import pandas as pd

# Load cleaned Kaggle data
clean_df = pd.read_csv("cleaned_dataset.csv")

# Make sure it has the right columns
clean_df.columns = [c.lower().strip() for c in clean_df.columns]
clean_df = clean_df[["text", "category"]]

print("Cleaned dataset rows:", len(clean_df))

# Optional: downsample to avoid huge training time
clean_sample = clean_df.sample(n=60000, random_state=42)  # 60k rows

# Load loan-specific dataset
loan_df = pd.read_csv("loan_dataset.csv")
loan_small = loan_df[["text", "primary_category"]].copy()
loan_small.columns = ["text", "category"]

print("Loan dataset rows:", len(loan_small))

# Merge them
final_df = pd.concat([clean_sample, loan_small], ignore_index=True)

print("Final merged rows:", len(final_df))
print(final_df["category"].value_counts())

# Shuffle
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save as dataset.csv (this is used by model.py)
final_df.to_csv("dataset.csv", index=False)

print("\n✅ dataset.csv created and ready for training!")
