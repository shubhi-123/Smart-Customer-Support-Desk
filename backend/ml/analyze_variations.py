
import pandas as pd
from collections import Counter

df = pd.read_csv("backend/data/raw/customer_support.csv")

# Each character in flags represents a linguistic tag
tag_counts = Counter()

for flags in df["flags"].dropna():
    tag_counts.update(set(flags))

print("\nLINGUISTIC TAG DISTRIBUTION")

for tag, count in tag_counts.most_common():
    print(f"{tag}: {count}")

# Analyze the number of different variations
df["variation_count"] = df["flags"].apply(
    lambda x: len(set(x))
)

print("\nNUMBER OF TAGS PER MESSAGE")
print(df["variation_count"].value_counts().sort_index())

# Analyze individual language phenomena
print("\nVARIATION EXAMPLES")

for tag, description in {
    "Q": "Colloquial",
    "Z": "Spelling errors",
    "W": "Offensive language",
    "I": "Interrogative",
    "P": "Politeness"
}.items():

    subset = df[df["flags"].str.contains(tag, na=False)]

    print(f"\n{description}: {len(subset)} examples")

    print(
        subset["instruction"]
        .sample(min(5, len(subset)), random_state=42)
        .to_list()
    )
