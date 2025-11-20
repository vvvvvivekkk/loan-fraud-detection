import os
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import pickle
from tqdm import tqdm

# ---------- Config ----------
CSV_PATH = "dataset.csv"
SAMPLE_SIZE = 30000     # change or set None to use full dataset
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
BATCH_SIZE = 128        # smaller if you run out of GPU/CPU memory
RANDOM_STATE = 42
# ----------------------------

# Load dataset
df = pd.read_csv(CSV_PATH)

# If user asked for sample but dataset is smaller, handle gracefully
if SAMPLE_SIZE is not None:
    n = min(SAMPLE_SIZE, len(df))
    df = df.sample(n=n, random_state=RANDOM_STATE).reset_index(drop=True)

# --- Clean text and labels ---
# Replace NaN in text with empty string and force string type
if "text" not in df.columns or "category" not in df.columns:
    raise ValueError("CSV must contain 'text' and 'category' columns")

df["text"] = df["text"].fillna("").astype(str)

# Drop rows where category is missing (cannot train on missing label)
df = df[~df["category"].isna()].reset_index(drop=True)
df["category"] = df["category"].astype(str)

X_texts = df["text"].tolist()
y_raw = df["category"].tolist()

# Quick sanity check (optional)
# find any weird non-string-like entries (should not be any after .astype(str))
bad_examples = [x for x in X_texts if x is None]
if bad_examples:
    print("Warning: found None in texts, converting to empty strings.")

# Label encode categories
le = LabelEncoder()
y = le.fit_transform(y_raw)

# Load embedding model (auto uses GPU if available and sentence-transformers has been set up)
embedder = SentenceTransformer(EMBED_MODEL_NAME)

# Helper: encode in chunks to avoid memory spikes and allow progress bar
def encode_in_chunks(texts, model, batch_size=128):
    embeddings_list = []
    for i in tqdm(range(0, len(texts), batch_size), desc="Embedding batches"):
        batch_texts = texts[i : i + batch_size]
        # embedder.encode returns numpy array
        emb = model.encode(batch_texts, show_progress_bar=False, batch_size=batch_size, convert_to_numpy=True)
        embeddings_list.append(emb)
    return np.vstack(embeddings_list)

# Create embeddings (chunked)
X_vec = encode_in_chunks(X_texts, embedder, batch_size=BATCH_SIZE)

# Train classifier
# Use 'saga' or 'lbfgs'/'sag' depending on size; saga handles multinomial & l1/l2 well.
clf = LogisticRegression(max_iter=2000, solver="saga", n_jobs=-1, random_state=RANDOM_STATE)
clf.fit(X_vec, y)

# Save model, embedder, and label encoder
with open("model.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

# Saving sentence-transformers model with pickle is okay (it stores config + weights paths),
# but if you prefer, you can save model locally with embedder.save("embedder_dir")
with open("embedder.pkl", "wb") as f:
    pickle.dump(embedder, f)

print("\n🎯 Model trained and saved: model.pkl, label_encoder.pkl, embedder.pkl")
