import pandas as pd

df = pd.read_csv("merged_raw.csv", low_memory=False)

# Normalize column names
df.columns = [c.lower().strip() for c in df.columns]

# ---- FIX: Remove duplicate column names ----
df = df.loc[:, ~df.columns.duplicated()]
print("✔ Duplicate columns removed!")

# ---- SELECT TEXT COLUMN ----
text_cols = [c for c in df.columns if c in ["text", "tweet", "comments"]]

if len(text_cols) == 0:
    print("❌ No text-like columns found")
    exit()

primary_text_col = text_cols[0]
print("✔ Using text column:", primary_text_col)

df["text_final"] = df[primary_text_col].astype(str)

# ---- LABEL MAPPING ----
def map_label(label):
    label = str(label).lower()

    mapping = {
        "offensive": "Harassment",
        "abusive": "Harassment",
        "toxic": "Harassment",
        "hate_speech": "Harassment",
        "sexism": "Harassment",
        "racism": "Harassment",
        "threat": "Threat",
        "none": "Legit",
        "clean": "Legit"
    }

    return mapping.get(label, "Harassment")

label_cols = [c for c in df.columns if c in ["label", "class", "oh_label"]]

if len(label_cols) == 0:
    print("⚠ No label column found, defaulting to Harassment")
    df["category"] = "Harassment"
else:
    primary_label_col = label_cols[0]
    print("✔ Using label column:", primary_label_col)
    df["category"] = df[primary_label_col].apply(map_label)

# ---- Final Dataset ----
final_df = df[["text_final", "category"]]
final_df.columns = ["text", "category"]

final_df.to_csv("cleaned_dataset.csv", index=False)

print("\n🎯 cleaned_dataset.csv CREATED!")
print("Total rows:", len(final_df))
print(final_df.head())
